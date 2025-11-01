# Installation Guide

This guide covers multiple ways to install and run the Prompt Builder tool, from development mode to system-wide installation.

## 📁 Project Structure

Your project should have this structure:

```
prompt-builder/
├── core/
│   ├── __init__.py
│   └── prompt_builder.py
├── prompt_components/
│   ├── role/
│   ├── task/
│   ├── context/
│   ├── constraints/
│   ├── examples/
│   ├── output_format/
│   ├── tone/
│   └── full_prompts/
├── setup.py
├── pyproject.toml
├── MANIFEST.in
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation Methods

### Method 1: Development Installation (Recommended for Development)

This installs the package in "editable" mode, so changes to the code are immediately reflected:

```bash
git clone https://github.com/craigsakuma/prompt-builder.git
cd prompt-builder
pip install -e .
```

**Benefits:**
- Changes to code take effect immediately
- No need to reinstall after modifications
- Best for active development

**Usage after install:**
```bash
prompt-builder
```

---

### Method 2: Regular Installation (Recommended for Users)

Install the package like any other Python package:

```bash
git clone https://github.com/craigsakuma/prompt-builder.git
cd prompt-builder
pip install .
```

**Benefits:**
- Clean, production-like installation
- Package is installed in site-packages
- Standard Python package behavior

**Usage after install:**
```bash
prompt-builder
```

---

### Method 3: Direct Execution (No Installation)

Run the script directly without installing:

```bash
git clone https://github.com/craigsakuma/prompt-builder.git
cd prompt-builder
python3 -m core.prompt_builder
```

**Benefits:**
- No installation required
- Good for testing before installation
- Works immediately after cloning

---

### Method 4: Create a Shell Alias (Quick & Simple)

Add this to your `~/.zshrc` or `~/.bashrc`:

```bash
alias prompt-builder='python3 /path/to/prompt-builder/core/prompt_builder.py'
```

Then reload your shell:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

**Benefits:**
- Very simple setup
- No package installation needed
- Easy to understand

**Usage:**
```bash
prompt-builder
```

---

### Method 5: Symbolic Link (System-Wide Access)

Create a symlink in your PATH:

```bash
# Make the script executable
chmod +x /path/to/prompt-builder/core/prompt_builder.py

# Create symlink (choose one location)
sudo ln -s /path/to/prompt-builder/core/prompt_builder.py /usr/local/bin/prompt-builder

# OR for user-only installation
mkdir -p ~/.local/bin
ln -s /path/to/prompt-builder/core/prompt_builder.py ~/.local/bin/prompt-builder
```

Make sure `~/.local/bin` is in your PATH (add to ~/.zshrc if needed):
```bash
export PATH="$HOME/.local/bin:$PATH"
```

**Benefits:**
- Works system-wide
- No Python package installation
- Traditional Unix approach

**Usage:**
```bash
prompt-builder
```

---

## 🎯 Recommended Setup

**Method 1** (Development Installation) with proper documentation:

### Setup Steps:

1. **Clone the repository**
   ```bash
   git clone https://github.com/craigsakuma/prompt-builder.git
   ```

2. **Install in development mode**
   ```bash
   cd /path/to/prompt-builder
   pip install -e .
   ```

3. **Run the tool**
   ```bash
   prompt-builder
   ```

4. **Optional: Install with optional dependencies**
   ```bash
   pip install -e ".[dev]"  # If you add dev dependencies later
   ```


---

## 🔧 Custom Component Path

All methods support custom component paths:

```bash
# If installed
prompt-builder /path/to/custom/components

# If running directly
python3 -m core.prompt_builder /path/to/custom/components
```


---

## 🐛 Troubleshooting

### "command not found: prompt-builder"

**After pip install:**
- Make sure pip's bin directory is in your PATH
- Try: `python3 -m pip install --user -e .`
- Or use: `python3 -m core.prompt_builder` directly

**After alias setup:**
- Make sure you ran `source ~/.zshrc`
- Check alias is set: `alias prompt-builder`

**After symlink:**
- Check symlink exists: `ls -la /usr/local/bin/prompt-builder`
- Make sure script is executable: `chmod +x core/prompt_builder.py`

### "ModuleNotFoundError"

Make sure you're in the project root and it's installed:
```bash
cd prompt-builder
pip install -e .
```

### Components not found

The tool looks for `prompt_components/` relative to the script location. Make sure your directory structure matches the expected layout.
