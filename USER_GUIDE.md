# User Guide

## Setup

1. Extract all files to a directory
2. Open terminal in that directory

### Option 1: Install (Recommended)
```bash
cd prompt-builder
pip install -e .
prompt-builder
```

### Option 2: Run Directly
```bash
cd prompt-builder
python3 core/prompt_builder.py
```

## First Time Usage

### Example 1: Simple Code Review Prompt

1. Select: `1` (Start New Prompt)
2. Select: `2` (Detailed template)
3. Role: Select `1` (expert_python_developer)
4. Task: Select `1` (code_review)
5. Context: Select `2` (production_environment)
6. Constraints: Select `3` (Skip)
7. Review the prompt
8. Choose option `2` to copy to clipboard

### Example 2: Documentation with Custom Component

1. Select: `1` (Start New Prompt)
2. Select: `4` (Custom template)
3. Enter: `2,3,6` (Task, Context, Output Format)
4. Task: Select `2` (write_documentation)
5. Context: Select `4` (Write custom)
   - Enter your custom context
   - Save it? `y`
   - Name: `api_documentation_context`
   - Description: `Context for API documentation`
6. Output Format: Select `1` (markdown)
7. Review and save

### Example 3: Load Existing Prompt

1. Select: `2` (Load Prompt from File)
2. Select `1` (code_review_production)
3. Copy to clipboard: `y`

### Example 4: Browse Components

1. Select: `3` (Browse/Edit Components)
2. Select `1` (View Role components)
3. See all available roles with descriptions
4. Press Enter to continue
5. Select `8` (Add new component)
6. Select component type
7. Enter content
8. Save with name and description

## Component Organization Tips

### Creating a New Component

**Option 1: Through the Tool**
- Use "Add new component" in Browse menu
- Enter content when prompted
- Provide name and description

**Option 2: Manually**
- Create a new .md file in appropriate folder
- Add description comment at top
- Write component content
- Save file

### Example Component Structure

```markdown
<!-- description: Senior software architect with system design expertise -->

You are a senior software architect with 15+ years of experience in 
designing large-scale distributed systems. You excel at creating 
scalable, maintainable architectures using modern design patterns 
and cloud technologies.
```

## Keyboard Shortcuts

- `Ctrl+C`: Exit the tool anytime
- `Enter` (twice): Finish multiline input
- `Enter`: Continue after viewing results

## Common Workflows

### Quick Prompt Building
```
Main Menu → 1 → 1 (Basic) → Select Task → Review → Copy
```

### Detailed Professional Prompt
```
Main Menu → 1 → 2 (Detailed) → Select All → Review → Save & Copy
```

### Reuse Saved Prompt
```
Main Menu → 2 → Select Prompt → Copy
```

### Build Component Library
```
Main Menu → 3 → 8 → Create Multiple Components
```

## Pro Tips

1. **Build Your Library First**
   - Spend time creating components you'll use often
   - Good components = consistent high-quality prompts

2. **Use Descriptive Names**
   - `expert_python_developer` ✓
   - `role1` ✗

3. **Save Successful Prompts**
   - When you get great results, save the prompt
   - Build a collection of proven prompts

4. **Combine Multiple Contexts/Constraints**
   - You can select multiple items for these types
   - Build complex, nuanced prompts

5. **Iterate on Components**
   - Refine components based on AI responses
   - Better components = better prompts

## Example Use Cases

### Code Review
- Role: expert_python_developer
- Task: code_review
- Context: production_environment
- Output: markdown

### Data Analysis Report
- Role: data_analyst
- Task: analyze_data
- Context: beginner_audience
- Output: step_by_step

### Quick Documentation
- Role: technical_writer
- Task: write_documentation
- Constraint: time_sensitive
- Output: markdown

## File Locations

- **Tool**: `core/prompt_builder.py`
- **Components/Saved Components**: `prompt_components/` folder
- **Your Saved Prompts**: `prompt_components/full_prompts/`

## Next Steps

1. Run the tool and explore the menus
2. View existing components
3. Create your first custom component
4. Build and save a complete prompt
5. Start building your component library!

---

Need help? Select option `4` (Help & Tips) from the main menu.
