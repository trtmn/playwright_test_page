# Playwright Test Page

A static HTML page designed for testing with Playwright. This page includes various HTML elements with IDs and ARIA attributes, making it perfect for beginners learning Playwright automation.

## Features

- **Form Elements**: Text inputs, email, password, number, date, select dropdowns, textarea, checkboxes, and radio buttons
- **Buttons**: Primary, secondary, danger, disabled, and modal trigger buttons
- **Images**: Gallery of cat images from [placecats.com](https://www.placecats.com)
- **Tables**: Data table with multiple rows and status badges
- **Lists**: Unordered and ordered lists
- **Alerts**: Success, error, and info alert messages
- **Modal Dialog**: Interactive modal for testing

All elements include:
- Unique IDs for easy selection
- ARIA labels and attributes for accessibility testing
- Semantic HTML structure

## View the Page

The page is published on GitHub Pages: [View Live](https://trtmn.github.io/playwright_test_page/)

## Local Development

Simply open `index.html` in your browser or serve it with a simple HTTP server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`

## Testing with Playwright

This page is designed to be tested with Playwright. You can use various selectors:

- `page.get_by_id("name-input")` - Select by ID
- `page.get_by_label("Full Name")` - Select by label
- `page.get_by_role("button", name="Submit Form")` - Select by role
- `page.get_by_alt_text("Cat placeholder image - Neo")` - Select images by alt text

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## GitHub Pages Setup

This repository uses GitHub Actions to automatically deploy to GitHub Pages. After pushing to the `main` branch:

1. Go to your repository settings
2. Navigate to "Pages" in the left sidebar
3. Under "Source", select "GitHub Actions"
4. The page will be automatically deployed on each push to main

