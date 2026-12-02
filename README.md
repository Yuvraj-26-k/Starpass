# Starpass

Starpass generates random passwords locally using Python's `secrets` module. Its interactive menu also offers a basic composition review with hidden input.

```powershell
python Starpassv1.1.py --animate
python Starpassv1.1.py --generate 24
```

The default length in the menu is 24. Generation accepts lengths from 1 to 1024 and prints the result to stdout. The composition review reports length and character categories. It cannot assess password reuse or estimate how easily a password can be guessed.
