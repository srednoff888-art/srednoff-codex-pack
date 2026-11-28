package lifecycle

import (
	"context"
	"errors"
	"fmt"
	"testing"
	"time"
)

type deliveryError struct{ cause error }

func (e *deliveryError) Error() string { return fmt.Sprintf("deliver: %v", e.cause) }
func (e *deliveryError) Unwrap() error { return e.cause }

func TestCanceledSendPreservesCause(t *testing.T) {
	ctx, cancel := context.WithCancel(context.Background())
	defer cancel()
	started := make(chan struct{})
	out := make(chan int)
	done := make(chan error, 1)
	go func() {
		close(started)
		select {
		case out <- 1:
			done <- nil
		case <-ctx.Done():
			done <- fmt.Errorf("worker: %w", &deliveryError{ctx.Err()})
		}
	}()
	<-started
	cancel()
	select {
	case err := <-done:
		var typed *deliveryError
		if !errors.Is(err, context.Canceled) || !errors.As(err, &typed) {
			t.Fatalf("missing cancellation or typed context: %v", err)
		}
	case <-time.After(2 * time.Second):
		t.Fatal("worker did not leave the blocked handoff")
	}
}
