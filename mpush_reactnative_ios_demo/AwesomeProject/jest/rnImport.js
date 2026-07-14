/**
 * Import React Native for tests, then restore Node timers/Promise.
 * RN 0.44's InitializeCore replaces setTimeout with bridge timers that
 * never fire under Jest, which stalls jasmine's async queue.
 */
import 'react-native';

const g = global;

if (g.originalSetTimeout) {
  g.setTimeout = g.originalSetTimeout;
}
if (g.originalClearTimeout) {
  g.clearTimeout = g.originalClearTimeout;
}
if (g.originalSetInterval) {
  g.setInterval = g.originalSetInterval;
}
if (g.originalClearInterval) {
  g.clearInterval = g.originalClearInterval;
}
if (g.originalSetImmediate) {
  g.setImmediate = g.originalSetImmediate;
}
if (g.originalClearImmediate) {
  g.clearImmediate = g.originalClearImmediate;
}
