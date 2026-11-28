import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.launch
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertTrue

@OptIn(ExperimentalCoroutinesApi::class)
class CoroutineOwnershipTest {
    @Test
    fun cancelAndJoinWaitsForCleanup() = runTest {
        val entered = CompletableDeferred<Unit>()
        var cleaned = false
        val child = launch {
            try {
                entered.complete(Unit)
                awaitCancellation()
            } finally {
                cleaned = true
            }
        }
        runCurrent()
        assertTrue(entered.isCompleted)
        child.cancelAndJoin()
        assertTrue(cleaned)
    }
}
