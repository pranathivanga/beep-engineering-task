# Engineering Task Notes

- Fixed case-sensitive city alias normalization using `casefold()`.
- Fixed experience parsing to select the lowest number in a range.
- Fixed duplicate detection by normalizing company, title and city.
- Added fresher filtering and case-insensitive city and role search.
- Added newest-first sorting using `posted_on`.
- Built a FastAPI GET `/jobs` endpoint with city, keyword and fresher filters.
- Used the existing JSON dataset; no database was introduced.
- Kept the original tests unchanged.
- Discarded unnecessary complexity and kept the implementation lightweight.