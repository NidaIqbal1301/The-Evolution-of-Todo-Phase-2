---
name: frontend-skill
description: Build pages, components, layouts, and styling for modern web applications.
---

# Frontend Skill – Pages, Components, Layouts, Styling

## Instructions

1. **Page Structure**
   - Organize content with semantic HTML
   - Use responsive layouts for mobile and desktop
   - Define clear sections for headers, main content, and footers

2. **Components**
   - Create reusable UI components
   - Separate presentation and logic for maintainability
   - Follow consistent naming conventions

3. **Styling**
   - Use CSS, Tailwind, or CSS-in-JS for styling
   - Apply consistent color schemes and spacing
   - Ensure accessibility (contrast, font sizes, ARIA attributes)

4. **Layout & Responsiveness**
   - Implement flexible grids and flexbox layouts
   - Handle breakpoints for various screen sizes
   - Optimize images and assets for fast loading

## Best Practices

- Keep components small and reusable
- Use semantic HTML and accessible patterns
- Prefer mobile-first design
- Maintain consistent typography, spacing, and color usage
- Document reusable components and design decisions
- Optimize performance with minimal DOM complexity

## Example Structure

```jsx
<section className="page-section">
  <header className="page-header">
    <h1 className="title">Page Title</h1>
  </header>
  <main className="content">
    <Card title="Feature 1" description="Description here" />
    <Card title="Feature 2" description="Description here" />
  </main>
  <footer className="page-footer">
    <p>&copy; 2026 Your Company</p>
  </footer>
</section>
