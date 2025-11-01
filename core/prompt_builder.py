#!/usr/bin/env python3
"""
Interactive CLI Prompt Builder with Markdown Components
Constructs prompts from pre-built components stored in markdown files
"""

import os
import sys
import re
from dataclasses import dataclass, field
from typing import List, Optional
from pathlib import Path


@dataclass
class Component:
    """Represents a prompt component"""
    name: str
    description: str
    content: str
    file_path: str


@dataclass
class PromptComponents:
    """Storage for selected prompt components"""
    role: Optional[Component] = None
    task: Optional[Component] = None
    context: List[Component] = field(default_factory=list)
    constraints: List[Component] = field(default_factory=list)
    examples: List[Component] = field(default_factory=list)
    output_format: Optional[Component] = None
    tone: Optional[Component] = None


class PromptBuilder:
    def __init__(self, base_path: str = None):
        # Default to prompt_components in parent directory of this script
        if base_path is None:
            script_dir = Path(__file__).parent.parent
            base_path = script_dir / "prompt_components"
        self.base_path = Path(base_path)
        self.components = PromptComponents()
        self.component_folders = {
            "role": "Role",
            "task": "Task",
            "context": "Context",
            "constraints": "Constraints",
            "examples": "Examples",
            "output_format": "Output Format",
            "tone": "Tone"
        }
        self.prompts_folder = self.base_path / "full_prompts"
        self.templates = {
            "basic": "Basic prompt (task only)",
            "detailed": "Detailed prompt (role, task, context, constraints)",
            "advanced": "Advanced prompt (all components)",
            "custom": "Custom (choose your components)"
        }
        self.ensure_folders_exist()
    
    def ensure_folders_exist(self):
        """Create component folders if they don't exist"""
        self.base_path.mkdir(parents=True, exist_ok=True)
        
        for folder in self.component_folders.keys():
            folder_path = self.base_path / folder
            folder_path.mkdir(exist_ok=True)
        
        self.prompts_folder.mkdir(exist_ok=True)
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def display_header(self):
        """Display the tool header"""
        print("=" * 70)
        print(" 🔧 PROMPT BUILDER - Component-Based System ".center(70))
        print("=" * 70)
        print()
    
    def display_menu(self):
        """Display main menu"""
        print("\n📋 MAIN MENU")
        print("-" * 40)
        print("1. Start New Prompt")
        print("2. Load Prompt from File")
        print("3. Browse/Edit Components")
        print("4. Help & Tips")
        print("5. Exit")
        print("-" * 40)
    
    def get_input(self, prompt: str, multiline: bool = False) -> str:
        """Get user input with optional multiline support"""
        if not multiline:
            return input(f"{prompt}: ").strip()
        
        print(f"{prompt} (press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if line == "" and len(lines) > 0 and lines[-1] == "":
                lines.pop()
                break
            lines.append(line)
        return "\n".join(lines).strip()
    
    def parse_markdown_component(self, file_path: Path) -> Optional[Component]:
        """Parse a markdown file to extract description and content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Look for description in format: <!-- description: ... -->
            desc_match = re.search(r'<!--\s*description:\s*(.+?)\s*-->', content, re.IGNORECASE)
            description = desc_match.group(1).strip() if desc_match else "No description"
            
            # Get the name from filename
            name = file_path.stem
            
            return Component(
                name=name,
                description=description,
                content=content,
                file_path=str(file_path)
            )
        except Exception as e:
            print(f"⚠️  Error reading {file_path}: {e}")
            return None
    
    def load_components_from_folder(self, folder_name: str) -> List[Component]:
        """Load all markdown components from a specific folder"""
        folder_path = self.base_path / folder_name
        components = []
        
        if not folder_path.exists():
            return components
        
        for md_file in sorted(folder_path.glob("*.md")):
            component = self.parse_markdown_component(md_file)
            if component:
                components.append(component)
        
        return components
    
    def display_component_list(self, components: List[Component], component_type: str) -> None:
        """Display a list of available components"""
        print(f"\n📚 Available {component_type} Components:")
        print("-" * 60)
        
        if not components:
            print("  No components found.")
            return
        
        for i, comp in enumerate(components, 1):
            print(f"{i}. {comp.name}")
            print(f"   └─ {comp.description}")
        
        print(f"{len(components) + 1}. Write custom {component_type.lower()}")
        print(f"{len(components) + 2}. Skip this component")
        print("-" * 60)
    
    def select_component(self, component_type: str, allow_multiple: bool = False) -> List[Component]:
        """Let user select one or more components of a specific type"""
        folder_name = component_type.lower().replace(" ", "_")
        components = self.load_components_from_folder(folder_name)
        
        print(f"\n{'='*60}")
        print(f" Selecting: {component_type.upper()} ".center(60, "="))
        print(f"{'='*60}")
        
        selected = []
        
        while True:
            self.display_component_list(components, component_type)
            
            if allow_multiple and selected:
                print(f"\n✓ Already selected: {len(selected)} component(s)")
            
            choice = input(f"\nSelect {'a' if allow_multiple else 'one'} {component_type.lower()} component: ").strip()
            
            try:
                idx = int(choice) - 1
                
                # Custom component
                if idx == len(components):
                    custom_content = self.get_input(f"Enter custom {component_type.lower()}", multiline=True)
                    if custom_content:
                        # Ask if they want to save
                        save_choice = input("Save this component for future use? (y/n): ").strip().lower()
                        if save_choice == 'y':
                            self.save_custom_component(component_type, custom_content)
                        
                        custom_comp = Component(
                            name="Custom",
                            description="User-created component",
                            content=custom_content,
                            file_path=""
                        )
                        selected.append(custom_comp)
                
                # Skip component
                elif idx == len(components) + 1:
                    break
                
                # Select existing component
                elif 0 <= idx < len(components):
                    selected.append(components[idx])
                    print(f"✓ Selected: {components[idx].name}")
                else:
                    print("❌ Invalid selection. Try again.")
                    continue
                
                # If not allowing multiple, break after first selection
                if not allow_multiple and selected:
                    break
                
                # Ask if they want to add more
                if allow_multiple and selected:
                    more = input("Add another component? (y/n): ").strip().lower()
                    if more != 'y':
                        break
            
            except ValueError:
                print("❌ Invalid input. Please enter a number.")
        
        return selected
    
    def save_custom_component(self, component_type: str, content: str):
        """Save a custom component to a markdown file"""
        name = input("Enter a name for this component: ").strip()
        if not name:
            name = "custom_component"
        
        # Sanitize filename
        name = re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '_')
        
        description = input("Enter a brief description: ").strip()
        if not description:
            description = "Custom component"
        
        folder_name = component_type.lower().replace(" ", "_")
        folder_path = self.base_path / folder_name
        file_path = folder_path / f"{name}.md"
        
        # Create markdown content with description
        md_content = f"<!-- description: {description} -->\n\n{content}"
        
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(md_content)
            print(f"✅ Component saved to: {file_path}")
        except Exception as e:
            print(f"❌ Error saving component: {e}")
    
    def choose_template(self) -> str:
        """Let user choose a prompt template"""
        print("\n🎨 Choose a Template:")
        print("-" * 40)
        for i, (key, desc) in enumerate(self.templates.items(), 1):
            print(f"{i}. {desc}")
        print("-" * 40)
        
        choice = input("Select template (1-4): ").strip()
        template_keys = list(self.templates.keys())
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(template_keys):
                return template_keys[idx]
        except ValueError:
            pass
        
        print("❌ Invalid choice. Using 'basic' template.")
        return "basic"
    
    def build_prompt_from_template(self, template: str):
        """Build prompt based on selected template"""
        print(f"\n🔨 Building {template.upper()} prompt...")
        
        if template == "basic":
            # Only task
            tasks = self.select_component("Task", allow_multiple=False)
            if tasks:
                self.components.task = tasks[0]
        
        elif template == "detailed":
            # Role, task, context, constraints
            roles = self.select_component("Role", allow_multiple=False)
            if roles:
                self.components.role = roles[0]
            
            tasks = self.select_component("Task", allow_multiple=False)
            if tasks:
                self.components.task = tasks[0]
            
            self.components.context = self.select_component("Context", allow_multiple=True)
            self.components.constraints = self.select_component("Constraints", allow_multiple=True)
        
        elif template == "advanced":
            # All components
            roles = self.select_component("Role", allow_multiple=False)
            if roles:
                self.components.role = roles[0]
            
            tasks = self.select_component("Task", allow_multiple=False)
            if tasks:
                self.components.task = tasks[0]
            
            self.components.context = self.select_component("Context", allow_multiple=True)
            self.components.constraints = self.select_component("Constraints", allow_multiple=True)
            self.components.examples = self.select_component("Examples", allow_multiple=True)
            
            output_formats = self.select_component("Output Format", allow_multiple=False)
            if output_formats:
                self.components.output_format = output_formats[0]
            
            tones = self.select_component("Tone", allow_multiple=False)
            if tones:
                self.components.tone = tones[0]
        
        elif template == "custom":
            # Let user choose which components
            print("\n🎨 Custom Prompt Builder")
            print("-" * 40)
            print("Select which components to include:")
            print("1. Role")
            print("2. Task")
            print("3. Context")
            print("4. Constraints")
            print("5. Examples")
            print("6. Output Format")
            print("7. Tone")
            print("-" * 40)
            
            choices = input("Enter component numbers (comma-separated, e.g., '1,2,3'): ").strip()
            selected = [int(x.strip()) for x in choices.split(",") if x.strip().isdigit()]
            
            if 1 in selected:
                roles = self.select_component("Role", allow_multiple=False)
                if roles:
                    self.components.role = roles[0]
            
            if 2 in selected:
                tasks = self.select_component("Task", allow_multiple=False)
                if tasks:
                    self.components.task = tasks[0]
            
            if 3 in selected:
                self.components.context = self.select_component("Context", allow_multiple=True)
            
            if 4 in selected:
                self.components.constraints = self.select_component("Constraints", allow_multiple=True)
            
            if 5 in selected:
                self.components.examples = self.select_component("Examples", allow_multiple=True)
            
            if 6 in selected:
                output_formats = self.select_component("Output Format", allow_multiple=False)
                if output_formats:
                    self.components.output_format = output_formats[0]
            
            if 7 in selected:
                tones = self.select_component("Tone", allow_multiple=False)
                if tones:
                    self.components.tone = tones[0]
    
    def start_new_prompt(self):
        """Start building a new prompt"""
        # Clear existing components
        self.components = PromptComponents()
        
        template = self.choose_template()
        self.build_prompt_from_template(template)
        
        # Display the constructed prompt
        self.display_constructed_prompt()
    
    def generate_final_prompt(self) -> str:
        """Generate the final prompt text from selected components"""
        sections = []
        
        if self.components.role:
            sections.append(self.components.role.content)
        
        if self.components.task:
            sections.append(self.components.task.content)
        
        if self.components.context:
            for ctx in self.components.context:
                sections.append(ctx.content)
        
        if self.components.constraints:
            for con in self.components.constraints:
                sections.append(con.content)
        
        if self.components.examples:
            for ex in self.components.examples:
                sections.append(ex.content)
        
        if self.components.output_format:
            sections.append(self.components.output_format.content)
        
        if self.components.tone:
            sections.append(self.components.tone.content)
        
        return "\n\n".join(sections)
    
    def display_constructed_prompt(self):
        """Display the constructed prompt for review"""
        prompt = self.generate_final_prompt()
        
        if not prompt.strip():
            print("\n❌ No components selected. Prompt is empty.")
            return
        
        print("\n" + "=" * 70)
        print(" 🎉 CONSTRUCTED PROMPT ".center(70, "="))
        print("=" * 70)
        print()
        print(prompt)
        print()
        print("=" * 70)
        
        # Options for what to do next
        print("\n📋 What would you like to do?")
        print("1. Save prompt to file")
        print("2. Copy to clipboard")
        print("3. Both")
        print("4. Return to menu")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice in ['1', '3']:
            self.save_prompt_to_file(prompt)
        
        if choice in ['2', '3']:
            self.copy_to_clipboard(prompt)
    
    def save_prompt_to_file(self, prompt: str):
        """Save the constructed prompt to a file"""
        filename = input("Enter filename (e.g., 'my_prompt.md'): ").strip()
        if not filename:
            filename = "constructed_prompt.md"
        
        if not filename.endswith('.md'):
            filename += '.md'
        
        # Save to both outputs and full_prompts folder
        try:
            # Save to outputs for user download
            output_path = Path("/mnt/user-data/outputs") / filename
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(prompt)
            print(f"✅ Prompt saved to: {output_path}")
            
            # Also save to full_prompts folder for reuse
            save_to_library = input("Also save to prompt library for future use? (y/n): ").strip().lower()
            if save_to_library == 'y':
                description = input("Enter a description for this prompt: ").strip()
                if description:
                    prompt_with_desc = f"<!-- description: {description} -->\n\n{prompt}"
                else:
                    prompt_with_desc = prompt
                
                library_path = self.prompts_folder / filename
                with open(library_path, 'w', encoding='utf-8') as f:
                    f.write(prompt_with_desc)
                print(f"✅ Also saved to library: {library_path}")
        
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    
    def copy_to_clipboard(self, prompt: str):
        """Copy prompt to clipboard"""
        try:
            import pyperclip
            pyperclip.copy(prompt)
            print("✅ Copied to clipboard!")
        except ImportError:
            print("⚠️  pyperclip not installed. Install with: pip install pyperclip --break-system-packages")
            print("📋 You can manually copy the prompt above.")
    
    def load_prompt_from_file(self):
        """Load a full prompt from the library"""
        print("\n📂 Loading Prompt from Library")
        print("-" * 60)
        
        # List available prompts
        prompts = list(self.prompts_folder.glob("*.md"))
        
        if not prompts:
            print("No saved prompts found in library.")
            return
        
        print("Available prompts:")
        for i, prompt_file in enumerate(sorted(prompts), 1):
            # Try to get description
            component = self.parse_markdown_component(prompt_file)
            if component:
                print(f"{i}. {component.name}")
                print(f"   └─ {component.description}")
        
        print("-" * 60)
        
        choice = input(f"\nSelect prompt (1-{len(prompts)}): ").strip()
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(prompts):
                prompt_file = sorted(prompts)[idx]
                with open(prompt_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Remove description comment if present
                content = re.sub(r'<!--\s*description:.*?-->\s*\n*', '', content, flags=re.IGNORECASE)
                
                print("\n" + "=" * 70)
                print(" 📄 LOADED PROMPT ".center(70, "="))
                print("=" * 70)
                print()
                print(content)
                print()
                print("=" * 70)
                
                # Offer to copy
                copy_choice = input("\nCopy to clipboard? (y/n): ").strip().lower()
                if copy_choice == 'y':
                    self.copy_to_clipboard(content)
        
        except (ValueError, IndexError):
            print("❌ Invalid selection.")
    
    def browse_edit_components(self):
        """Browse and edit component library"""
        while True:
            print("\n📚 Browse/Edit Components")
            print("-" * 40)
            print("1. View Role components")
            print("2. View Task components")
            print("3. View Context components")
            print("4. View Constraints components")
            print("5. View Examples components")
            print("6. View Output Format components")
            print("7. View Tone components")
            print("8. Add new component")
            print("9. Delete component")
            print("10. Back to main menu")
            print("-" * 40)
            
            choice = input("Select option (1-10): ").strip()
            
            if choice == '10':
                break
            elif choice in ['1', '2', '3', '4', '5', '6', '7']:
                component_types = ['Role', 'Task', 'Context', 'Constraints', 'Examples', 'Output Format', 'Tone']
                comp_type = component_types[int(choice) - 1]
                self.view_components_in_folder(comp_type)
            elif choice == '8':
                self.add_new_component()
            elif choice == '9':
                self.delete_component()
    
    def view_components_in_folder(self, component_type: str):
        """View all components in a folder"""
        folder_name = component_type.lower().replace(" ", "_")
        components = self.load_components_from_folder(folder_name)
        
        print(f"\n📁 {component_type} Components")
        print("=" * 60)
        
        if not components:
            print("No components found.")
        else:
            for comp in components:
                print(f"\n📄 {comp.name}")
                print(f"Description: {comp.description}")
                print(f"File: {comp.file_path}")
                print("-" * 60)
    
    def add_new_component(self):
        """Add a new component to the library"""
        print("\n➕ Add New Component")
        print("-" * 40)
        print("Select component type:")
        for i, comp_type in enumerate(self.component_folders.values(), 1):
            print(f"{i}. {comp_type}")
        print("-" * 40)
        
        choice = input(f"Select type (1-{len(self.component_folders)}): ").strip()
        
        try:
            idx = int(choice) - 1
            component_type = list(self.component_folders.values())[idx]
            
            content = self.get_input(f"Enter {component_type} content", multiline=True)
            if content:
                self.save_custom_component(component_type, content)
        except (ValueError, IndexError):
            print("❌ Invalid selection.")
    
    def delete_component(self):
        """Delete a component from the library"""
        print("\n🗑️  Delete Component")
        print("-" * 40)
        print("Select component type:")
        for i, comp_type in enumerate(self.component_folders.values(), 1):
            print(f"{i}. {comp_type}")
        print("-" * 40)
        
        choice = input(f"Select type (1-{len(self.component_folders)}): ").strip()
        
        try:
            idx = int(choice) - 1
            component_type = list(self.component_folders.values())[idx]
            folder_name = list(self.component_folders.keys())[idx]
            
            components = self.load_components_from_folder(folder_name)
            
            if not components:
                print("No components found to delete.")
                return
            
            print(f"\n{component_type} components:")
            for i, comp in enumerate(components, 1):
                print(f"{i}. {comp.name} - {comp.description}")
            
            del_choice = input(f"\nSelect component to delete (1-{len(components)}): ").strip()
            del_idx = int(del_choice) - 1
            
            if 0 <= del_idx < len(components):
                confirm = input(f"Delete '{components[del_idx].name}'? (y/n): ").strip().lower()
                if confirm == 'y':
                    os.remove(components[del_idx].file_path)
                    print(f"✅ Deleted: {components[del_idx].name}")
        
        except (ValueError, IndexError):
            print("❌ Invalid selection.")
        except Exception as e:
            print(f"❌ Error deleting component: {e}")
    
    def show_help(self):
        """Display help and tips"""
        print("\n" + "=" * 70)
        print(" 💡 PROMPT BUILDER HELP ".center(70))
        print("=" * 70)
        print("""
COMPONENT-BASED SYSTEM:
This tool uses pre-built markdown components stored in organized folders.
Each component is a reusable piece that you can mix and match.

FOLDER STRUCTURE:
- prompt_components/
  ├── role/           (Who should the AI be?)
  ├── task/           (What should be done?)
  ├── context/        (Background information)
  ├── constraints/    (Rules and limitations)
  ├── examples/       (Input/output examples)
  ├── output_format/  (How to structure responses)
  ├── tone/           (Communication style)
  └── full_prompts/   (Complete saved prompts)

COMPONENT FORMAT:
Each markdown file should start with a description:
<!-- description: Your description here -->

WORKFLOW:
1. Start New Prompt → Choose template → Select components
2. Review constructed prompt
3. Save and/or copy to clipboard
4. Reuse components in future prompts

TIPS:
✓ Build a library of reusable components
✓ Use descriptive names and descriptions
✓ Combine multiple context/constraints/examples
✓ Save successful prompts for future reference
✓ Edit and refine components over time
        """)
        print("=" * 70)
    
    def run(self):
        """Main application loop"""
        self.clear_screen()
        self.display_header()
        print("Welcome! Build prompts from reusable markdown components.\n")
        print(f"Components folder: {self.base_path}")
        
        while True:
            self.display_menu()
            choice = input("\nSelect an option (1-5): ").strip()
            
            if choice == "1":
                self.start_new_prompt()
            elif choice == "2":
                self.load_prompt_from_file()
            elif choice == "3":
                self.browse_edit_components()
            elif choice == "4":
                self.show_help()
            elif choice == "5":
                print("\n👋 Thanks for using Prompt Builder! Goodbye!")
                break
            else:
                print("❌ Invalid option. Please try again.")
            
            input("\nPress Enter to continue...")




def main():
    """Entry point for the application"""
    # Allow custom base path via command line argument
    base_path = sys.argv[1] if len(sys.argv) > 1 else None
    
    builder = PromptBuilder(base_path)
    try:
        builder.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()