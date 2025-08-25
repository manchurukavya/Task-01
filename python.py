pystr="malayalam"
if pystr==pystr[::-1]:
    print("Yes,this is palindram")
else:
    print("No,this is not palindram")


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(7))


import re

def are_anagrams(a: str, b: str) -> bool:
    fa = re.sub(r'[^0-9a-zA-Z]', '', a).lower()
    fb = re.sub(r'[^0-9a-zA-Z]', '', b).lower()
    return sorted(fa) == sorted(fb)

print(are_anagrams("Listen", "Silent"))          
print(are_anagrams("Dormitory", "Dirty room!!")) 
print(are_anagrams("Hello", "Olelh!"))           
print(are_anagrams("Apple", "Papel "))           
print(are_anagrams("Test", "Taste"))            




