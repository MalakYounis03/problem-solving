s = input()
terms = s.split('+')
terms.sort(key=int)
print('+'.join(terms))