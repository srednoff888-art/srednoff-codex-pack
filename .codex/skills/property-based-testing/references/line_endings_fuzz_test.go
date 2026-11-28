package linetraces

import (
	"bytes"
	"testing"
)

func countCRLF(data []byte) int {
	count := 0
	for index := 1; index < len(data); index++ {
		if data[index-1] == '\r' && data[index] == '\n' {
			count++
		}
	}
	return count
}

func FuzzCountCRLF(f *testing.F) {
	for _, seed := range [][]byte{nil, []byte("\r"), []byte("\n"), []byte("a\r\n"), []byte("\r\n\r\n")} {
		f.Add(seed)
	}
	f.Fuzz(func(t *testing.T, data []byte) {
		if len(data) > 4096 {
			t.Skip()
		}
		if got, want := countCRLF(data), bytes.Count(data, []byte("\r\n")); got != want {
			t.Fatalf("line ending count: got %d, want %d", got, want)
		}
	})
}
