# 🔧 Prompt Builder - Component-Based System

An interactive CLI tool for building high-quality prompts using reusable markdown components.

## 🌟 Features

- **Component-Based Architecture**: Build prompts from reusable markdown components
- **Organized Library**: Components organized by type (role, task, context, etc.)
- **Template System**: Quick-start with pre-defined templates
- **Interactive Selection**: Browse and select components with descriptions
- **Custom Components**: Create and save your own components
- **Prompt Library**: Save complete prompts for future reuse
- **Clipboard Support**: Copy prompts directly to clipboard

## 📁 Folder Structure

```
prompt_components/
├── role/               # Who should the AI be?
├── task/               # What should be done?
├── context/            # Background information
├── constraints/        # Rules and limitations
├── examples/           # Input/output examples
├── output_format/      # How to structure responses
├── tone/               # Communication style
└── full_prompts/       # Complete saved prompts
```

## 📖 Quick Start Guide

### Installation

1. Ensure you have Python 3.6+ installed
2. (Optional) Install pyperclip for clipboard support:
   ```bash
   pip install pyperclip --break-system-packages
   ```
3. **Clone the repository**
   ```bash
   git clone https://github.com/craigsakuma/prompt-builder.git
   cd prompt-builder
   pip install -e .
   ```

### Running the Tool

```bash
prompt-builder
```

Alternatively, run directly without installation:
```bash
python3 core/prompt_builder.py
```

### Main Menu Options

1. **Start New Prompt**: Build a new prompt from components
2. **Load Prompt from File**: Load a saved prompt from the library
3. **Browse/Edit Components**: View, add, or delete components
4. **Help & Tips**: View detailed help information
5. **Exit**: Close the application

### Building a Prompt

1. Choose **Start New Prompt** from the main menu
2. Select a template:
   - **Basic**: Task only (quickest option)
   - **Detailed**: Role, task, context, constraints
   - **Advanced**: All component types
   - **Custom**: Choose which components to include

3. For each component type:
   - View the list of available components with descriptions
   - Select a component by number, OR
   - Choose "Write custom" to enter your own text
   - Option to save custom components for future use

4. Review the constructed prompt
5. Choose to save, copy to clipboard, or both

### Component Format

Each markdown component file should include a description comment at the top:

```markdown
<!-- description: Brief description of this component -->

Your component content here...
```

**Example Role Component** (`expert_python_developer.md`):
```markdown
<!-- description: Expert Python developer with focus on clean, efficient code -->

You are an expert Python developer with over 10 years of experience. 
You specialize in writing clean, maintainable, and efficient code 
following best practices and PEP 8 guidelines.
```

## 📚 Example Components Included
 - [View Component Library Documentation](COMPONENT_LIBRARY.md)

### Roles
- **expert_python_developer**: Python expert focused on clean code
- **technical_writer**: Skilled at creating clear documentation
- **data_analyst**: Expert in data analysis and visualization

### Tasks
- **code_review**: Review code for quality and bugs
- **write_documentation**: Create comprehensive documentation
- **analyze_data**: Perform data analysis and provide insights

### Context
- **beginner_audience**: Content for beginners
- **production_environment**: Production deployment considerations

### Constraints
- **time_sensitive**: Quick, practical solutions
- **no_external_dependencies**: Use only standard library
- **max_100_lines**: Keep code concise

### Output Formats
- **markdown**: Well-structured markdown
- **step_by_step**: Numbered step-by-step guide
- **json**: Valid JSON format

### Tones
- **professional**: Formal business communication
- **casual_friendly**: Friendly and conversational
- **technical_precise**: Technical and accurate

## 💡 Tips for Creating Components

1. **Be Specific**: Clear, detailed components produce better results
2. **Add Descriptions**: Always include descriptive comments
3. **Stay Focused**: Each component should have a single, clear purpose
4. **Use Examples**: Include examples in your components when helpful
5. **Iterate**: Refine components based on results
6. **Organize**: Use descriptive filenames (e.g., `expert_python_dev.md`)

## 🔄 Workflow Example

```
1. Start New Prompt
2. Choose "Detailed" template
3. Select Role: expert_python_developer
4. Select Task: code_review
5. Select Context: production_environment
6. Select Constraint: no_external_dependencies
7. Review constructed prompt
8. Save to library and copy to clipboard
9. Use prompt with your AI assistant
```

## 🛠️ Advanced Features

### Browse/Edit Components Menu

- **View Components**: Browse all components by type
- **Add New Component**: Create and save new components
- **Delete Component**: Remove components from library

### Saving Prompts

- Save to outputs folder for immediate use
- Save to prompt library for future reuse
- Add descriptions to saved prompts

### Loading Prompts

- View all saved prompts with descriptions
- Load and copy to clipboard
- Reuse successful prompts

## 📝 Component Categories Explained

### Role
Defines who the AI should be. Sets the expertise level and perspective.
- Examples: developer, analyst, writer, teacher, consultant

### Task
Specifies what needs to be accomplished.
- Examples: review code, write documentation, analyze data, create design

### Context
Provides background information to help the AI understand the situation.
- Examples: audience level, environment, industry, use case

### Constraints
Sets boundaries and requirements for the solution.
- Examples: time limits, resource restrictions, length limits, forbidden approaches

### Examples
Shows the AI what you want through concrete input/output examples.
- Use when: the task is complex, format is specific, or ambiguity exists

### Output Format
Specifies how the response should be structured.
- Examples: markdown, JSON, step-by-step, bullet points, table

### Tone
Sets the communication style and voice.
- Examples: professional, casual, technical, persuasive, educational

## 🎯 Best Practices

1. **Start Simple**: Begin with basic templates and add complexity as needed
2. **Build Your Library**: Create components you use frequently
3. **Use Descriptive Names**: Make components easy to find
4. **Combine Wisely**: Not every prompt needs all component types
5. **Test and Iterate**: Refine components based on AI responses
6. **Save Successful Prompts**: Build a library of proven prompts
7. **Share Components**: Export and share your best components

## 🤝 Contributing Components

To add your own components:

1. Create a markdown file in the appropriate folder
2. Add a description comment at the top
3. Write clear, focused content
4. Use the tool or manually save to the folder

## 📄 Example Complete Prompt

Here's what a constructed prompt looks like:

```
You are an expert Python developer with over 10 years of experience.

Review the provided code for:
- Bugs and potential errors
- Code quality and readability
- Performance issues

Context: Production Environment
This code will be deployed to production serving real users.

Constraint: Time Sensitive
Focus on quick, practical solutions.

Output Format: Markdown
Use clear headings and code blocks.

Tone: Professional
Use a professional, formal tone.
```

## 🔍 Troubleshooting

**Components not showing up?**
- Check that .md files are in the correct folder
- Verify the description comment format

**Clipboard not working?**
- Install pyperclip: `pip install pyperclip --break-system-packages`

**Custom path not working?**
- Use absolute paths when specifying custom directories
- Ensure the directory exists and is readable

## 📋 Requirements

- Python 3.6+
- pyperclip (optional, for clipboard support)

## 🎉 Happy Prompting!

Build better prompts faster with reusable, organized components!
