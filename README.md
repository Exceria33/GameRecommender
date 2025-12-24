# Game Recommendation Program 

**A small Python CLI that recommends games based on genres/tags the user selects.**  
Type letters to filter genres, build a selection, and get recommended games from a local data library.

## Features 
- Filter genres/tags by typing one or more letters
- Combine multiple genres/tags to narrow results
- Print game details (name, achievements, size)
- Unit tests and a smoke test to validate core behavior

## Quickstart — Run locally 
1. Create and activate a virtual environment:
   - python -m venv .venv
   - source .venv/bin/activate  (Linux/macOS) or `.venv\Scripts\activate` (Windows)
2. (Optional) Install dependencies (none required for core, add any test/dev deps to a requirements file)
3. Run the program:
   - python Script.py
   - Follow prompts to view genres, select tags, and show matching games

## Tests 
Run unit tests with:

```bash
python -m unittest discover -v -s ./tests -p "test_*.py"
```

(Or `pytest` if you prefer to switch test runners later.) Example: tests include Hashmap and input helper tests plus a smoke test for the interactive flow.

## Project Structure
- `Script.py` — CLI driver and interactive flow  
- `CreateLibrary.py` — parse `GameList.txt` and create hash libraries  
- `GamesGenre.py` — list of genres and mapping of games → genres  
- `DataStructure.py` — Node, Linkedlist, Hashmaps implementations  
- `InputAndVerification.py` — small input validation helpers  
- `GameList.txt` — source list of games and details  
- `tests/` — unit tests (run with unittest discover)

## Notes & TODOs 
- Add a license if you plan to publish (e.g., MIT).  
- Consider adding docstring linting or CI (e.g., GitHub Actions) to run tests automatically.  
- Consider refactoring globals into a Recommender class for easier unit testing.
## License
This project is licensed under the GNU General Public License v3.0 (GPL-3.0). See the `LICENSE` file for details.

**Note:** This repository is a personal learning assignment created by the author. While the code is licensed under GPL-3.0 and may be reused under that license, please **do not reuse or submit this work verbatim for coursework or assignments**.

## Contributing 
Thank you for your interest, but this project is not accepting contributions at this time. If you have questions about the code or want to discuss approaches, please open an issue or contact the author.

---

Would you like me to also add CI (GitHub Actions) to run tests on push, or add docstring linting (pydocstyle)? Feel free to pick one.