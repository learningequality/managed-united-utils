const { pluralize, formatDuration } = require('./format');

test('pluralize uses the singular for one', () => {
  expect(pluralize(1, 'lesson')).toBe('1 lesson');
});

test('pluralize appends s by default', () => {
  expect(pluralize(3, 'lesson')).toBe('3 lessons');
});

test('formatDuration pads seconds', () => {
  expect(formatDuration(65)).toBe('1:05');
  expect(formatDuration(7)).toBe('0:07');
});
