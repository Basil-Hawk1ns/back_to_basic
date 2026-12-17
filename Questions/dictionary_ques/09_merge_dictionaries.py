'''Given first = {'a': 1, 'shared': 'first'} and second = {'b': 2,
'shared': 'second'}, merge the dictionaries using update() and also using the
| operator. Test with the key that is present in both and note which value
wins.'''


first = {'a': 1, 'shared': 'first'}
second = {'b': 2,'shared': 'second'}
first.update(second)
print(first)
print(first|second)