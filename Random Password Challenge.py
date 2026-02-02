import random
import string

# Simple random password
characters=string.ascii_letters+string.digits+string.punctuation
password="join(random.choice(characters) for_in range(8))"
print(password)