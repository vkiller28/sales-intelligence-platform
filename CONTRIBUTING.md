# Contributing Guidelines

Thank you for considering contributing to the Retail Sales Analytics Dashboard!

## Development Setup
1. Fork the repository
2. Clone your fork locally
3. Set up Python virtual environment
4. Install dependencies: `pip install -r requirements.txt`
5. Run the dashboard: `streamlit run app.py`

## Code Style
- Follow PEP 8 conventions
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Update documentation when changing functionality

## Project Architecture
- `app.py`: Main application entry point
- `pages/`: Streamlit page modules (one per dashboard tab)
- `core/`: Business logic (data processing, analytics)
- `utils/`: Utility functions
- `components/`: Reusable UI components
- `assets/`: Static files (CSS, images)

## Adding New Features
1. Create new module in appropriate folder
2. Import and integrate in app.py if needed
3. Test thoroughly
4. Update documentation
5. Submit pull request

## Testing
- Test all interactive features
- Verify data loading works correctly
- Check visualizations render properly
- Test on different screen sizes

## Pull Request Process
1. Update CHANGELOG.md with your changes
2. Update README.md if needed
3. Ensure code follows style guidelines
4. Test all functionality
5. Submit PR with clear description

## Questions?
Open an issue for discussion before starting major changes.
