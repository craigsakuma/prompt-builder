#!/usr/bin/env python3
"""
Interactive CLI Prompt Builder
Helps construct well-structured prompts with various components
"""

import os
import sys
from dataclasses import dataclass, field
from typing import List, Optional
import json


@dataclass
class PromptComponents:
    """Storage for prompt components"""
    role: str = ""
    task: str = ""
    context: List[str] = field(default_factory=list)
    constraints: List[str] = field(default_factory=list)
    examples: List[str] = field(default_factory=list)
    output_format: str = ""
    tone: str = ""
    additional_instructions: List[str] = field(default_factory=list)


class PromptBuilder:
    def __init__(self):
        self.components = PromptComponents()
        self.templates = {
            "basic": "Basic prompt (task only)",
            "detailed": "Detailed prompt (role, task, context, constraints)",
            "advanced": "Advanced prompt (all components)",
            "custom": "Custom (choose your components)"
        }
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def display_header(self):
        """Display the tool header"""
        print("=" * 70)
        print(" 🔧 PROMPT BUILDER - Craft Better Prompts ".center(70))
        print("=" * 70)
        print()
    
    def display_menu(self):
        """Display main menu"""
        print("\n📋 MAIN MENU")
        print("-" * 40)
        print("1. Start New Prompt")
        print("2. Load Prompt from File")
        print("3. View Current Prompt")
        print("4. Edit Components")
        print("5. Generate Final Prompt")
        print("6. Save Prompt to File")
        print("7. Clear All")
        print("8. Help & Tips")
        print("9. Exit")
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
                lines.pop()  # Remove the last empty line
                break
            lines.append(line)
        return "\n".join(lines).strip()
    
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
    
    def build_basic(self):
        """Build a basic prompt"""
        print("\n📝 Basic Prompt Builder")
        print("-" * 40)
        self.components.task = self.get_input("What task do you want to accomplish?", multiline=True)
    
    def build_detailed(self):
        """Build a detailed prompt"""
        print("\n📝 Detailed Prompt Builder")
        print("-" * 40)
        
        self.components.role = self.get_input("What role should the AI assume? (e.g., 'expert Python developer')")
        self.components.task = self.get_input("What task do you want to accomplish?", multiline=True)
        
        print("\n➕ Add context (optional, press Enter to skip):")
        while True:
            context = self.get_input("Context item (or press Enter when done)")
            if not context:
                break
            self.components.context.append(context)
        
        print("\n🚫 Add constraints (optional, press Enter to skip):")
        while True:
            constraint = self.get_input("Constraint (or press Enter when done)")
            if not constraint:
                break
            self.components.constraints.append(constraint)
    
    def build_advanced(self):
        """Build an advanced prompt with all components"""
        self.build_detailed()
        
        print("\n📚 Add examples (optional, press Enter to skip):")
        while True:
            example = self.get_input("Example (or press Enter when done)", multiline=True)
            if not example:
                break
            self.components.examples.append(example)
        
        self.components.output_format = self.get_input(
            "Desired output format (e.g., 'JSON', 'markdown', 'step-by-step')"
        )
        
        self.components.tone = self.get_input(
            "Desired tone (e.g., 'professional', 'casual', 'technical')"
        )
        
        print("\n➕ Additional instructions (optional, press Enter to skip):")
        while True:
            instruction = self.get_input("Instruction (or press Enter when done)")
            if not instruction:
                break
            self.components.additional_instructions.append(instruction)
    
    def build_custom(self):
        """Build a custom prompt by selecting components"""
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
        print("8. Additional Instructions")
        print("-" * 40)
        
        choices = input("Enter component numbers (comma-separated, e.g., '1,2,3'): ").strip()
        selected = [int(x.strip()) for x in choices.split(",") if x.strip().isdigit()]
        
        if 1 in selected:
            self.components.role = self.get_input("Role")
        if 2 in selected:
            self.components.task = self.get_input("Task", multiline=True)
        if 3 in selected:
            print("\n➕ Add context:")
            while True:
                context = self.get_input("Context item (or press Enter when done)")
                if not context:
                    break
                self.components.context.append(context)
        if 4 in selected:
            print("\n🚫 Add constraints:")
            while True:
                constraint = self.get_input("Constraint (or press Enter when done)")
                if not constraint:
                    break
                self.components.constraints.append(constraint)
        if 5 in selected:
            print("\n📚 Add examples:")
            while True:
                example = self.get_input("Example (or press Enter when done)", multiline=True)
                if not example:
                    break
                self.components.examples.append(example)
        if 6 in selected:
            self.components.output_format = self.get_input("Output format")
        if 7 in selected:
            self.components.tone = self.get_input("Tone")
        if 8 in selected:
            print("\n➕ Additional instructions:")
            while True:
                instruction = self.get_input("Instruction (or press Enter when done)")
                if not instruction:
                    break
                self.components.additional_instructions.append(instruction)
    
    def start_new_prompt(self):
        """Start building a new prompt"""
        template = self.choose_template()
        
        if template == "basic":
            self.build_basic()
        elif template == "detailed":
            self.build_detailed()
        elif template == "advanced":
            self.build_advanced()
        elif template == "custom":
            self.build_custom()
        
        print("\n✅ Prompt components added successfully!")
    
    def view_current_prompt(self):
        """Display the current prompt structure"""
        print("\n👀 Current Prompt Components")
        print("=" * 60)
        
        if self.components.role:
            print(f"\n🎭 ROLE:\n{self.components.role}")
        
        if self.components.task:
            print(f"\n📋 TASK:\n{self.components.task}")
        
        if self.components.context:
            print("\n📍 CONTEXT:")
            for i, ctx in enumerate(self.components.context, 1):
                print(f"  {i}. {ctx}")
        
        if self.components.constraints:
            print("\n🚫 CONSTRAINTS:")
            for i, con in enumerate(self.components.constraints, 1):
                print(f"  {i}. {con}")
        
        if self.components.examples:
            print("\n📚 EXAMPLES:")
            for i, ex in enumerate(self.components.examples, 1):
                print(f"  {i}. {ex}")
        
        if self.components.output_format:
            print(f"\n📤 OUTPUT FORMAT:\n{self.components.output_format}")
        
        if self.components.tone:
            print(f"\n🎵 TONE:\n{self.components.tone}")
        
        if self.components.additional_instructions:
            print("\n➕ ADDITIONAL INSTRUCTIONS:")
            for i, inst in enumerate(self.components.additional_instructions, 1):
                print(f"  {i}. {inst}")
        
        print("=" * 60)
    
    def edit_components(self):
        """Edit existing prompt components"""
        print("\n✏️  Edit Components")
        print("-" * 40)
        print("1. Role")
        print("2. Task")
        print("3. Context")
        print("4. Constraints")
        print("5. Examples")
        print("6. Output Format")
        print("7. Tone")
        print("8. Additional Instructions")
        print("9. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select component to edit (1-9): ").strip()
        
        if choice == "1":
            self.components.role = self.get_input("New role")
        elif choice == "2":
            self.components.task = self.get_input("New task", multiline=True)
        elif choice == "3":
            self.components.context = []
            print("Re-enter context items:")
            while True:
                context = self.get_input("Context item (or press Enter when done)")
                if not context:
                    break
                self.components.context.append(context)
        elif choice == "4":
            self.components.constraints = []
            print("Re-enter constraints:")
            while True:
                constraint = self.get_input("Constraint (or press Enter when done)")
                if not constraint:
                    break
                self.components.constraints.append(constraint)
        elif choice == "5":
            self.components.examples = []
            print("Re-enter examples:")
            while True:
                example = self.get_input("Example (or press Enter when done)", multiline=True)
                if not example:
                    break
                self.components.examples.append(example)
        elif choice == "6":
            self.components.output_format = self.get_input("New output format")
        elif choice == "7":
            self.components.tone = self.get_input("New tone")
        elif choice == "8":
            self.components.additional_instructions = []
            print("Re-enter additional instructions:")
            while True:
                instruction = self.get_input("Instruction (or press Enter when done)")
                if not instruction:
                    break
                self.components.additional_instructions.append(instruction)
    
    def generate_final_prompt(self) -> str:
        """Generate the final prompt text"""
        sections = []
        
        if self.components.role:
            sections.append(f"You are {self.components.role}.")
        
        if self.components.task:
            sections.append(f"{self.components.task}")
        
        if self.components.context:
            context_text = "Context:\n" + "\n".join(f"- {ctx}" for ctx in self.components.context)
            sections.append(context_text)
        
        if self.components.constraints:
            constraints_text = "Constraints:\n" + "\n".join(f"- {con}" for con in self.components.constraints)
            sections.append(constraints_text)
        
        if self.components.examples:
            examples_text = "Examples:\n" + "\n\n".join(f"Example {i}:\n{ex}" for i, ex in enumerate(self.components.examples, 1))
            sections.append(examples_text)
        
        if self.components.output_format:
            sections.append(f"Output Format: {self.components.output_format}")
        
        if self.components.tone:
            sections.append(f"Please use a {self.components.tone} tone.")
        
        if self.components.additional_instructions:
            additional_text = "Additional Instructions:\n" + "\n".join(f"- {inst}" for inst in self.components.additional_instructions)
            sections.append(additional_text)
        
        return "\n\n".join(sections)
    
    def display_final_prompt(self):
        """Display the final generated prompt"""
        prompt = self.generate_final_prompt()
        
        if not prompt.strip():
            print("\n❌ No prompt components have been added yet!")
            return
        
        print("\n" + "=" * 70)
        print(" 🎉 FINAL PROMPT ".center(70, "="))
        print("=" * 70)
        print()
        print(prompt)
        print()
        print("=" * 70)
        
        # Copy to clipboard option
        copy_choice = input("\nCopy to clipboard? (y/n): ").strip().lower()
        if copy_choice == 'y':
            try:
                import pyperclip
                pyperclip.copy(prompt)
                print("✅ Copied to clipboard!")
            except ImportError:
                print("⚠️  pyperclip not installed. Install with: pip install pyperclip")
                print("📋 You can manually copy the prompt above.")
    
    def save_to_file(self):
        """Save prompt to a file"""
        filename = input("Enter filename (e.g., 'my_prompt.txt'): ").strip()
        if not filename:
            filename = "prompt.txt"
        
        prompt = self.generate_final_prompt()
        
        try:
            filepath = f"/mnt/user-data/outputs/{filename}"
            with open(filepath, 'w') as f:
                f.write(prompt)
            print(f"✅ Prompt saved to {filepath}")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    
    def load_from_file(self):
        """Load prompt from a file"""
        filename = input("Enter filename to load: ").strip()
        
        try:
            with open(filename, 'r') as f:
                content = f.read()
            
            # Simple parsing - just load as task for now
            self.components.task = content
            print("✅ Prompt loaded successfully!")
        except FileNotFoundError:
            print(f"❌ File '{filename}' not found.")
        except Exception as e:
            print(f"❌ Error loading file: {e}")
    
    def clear_all(self):
        """Clear all prompt components"""
        confirm = input("Are you sure you want to clear all components? (y/n): ").strip().lower()
        if confirm == 'y':
            self.components = PromptComponents()
            print("✅ All components cleared!")
    
    def show_help(self):
        """Display help and tips"""
        print("\n" + "=" * 70)
        print(" 💡 PROMPT BUILDING TIPS ".center(70))
        print("=" * 70)
        print("""
1. BE SPECIFIC: Clear, detailed prompts get better results
   ❌ "Write about dogs"
   ✅ "Write a 500-word article about dog training for first-time owners"

2. PROVIDE CONTEXT: Help the AI understand your needs
   - Background information
   - Target audience
   - Purpose of the content

3. SET CONSTRAINTS: Define boundaries and requirements
   - Length limits
   - Style requirements
   - What to avoid

4. USE EXAMPLES: Show what you want
   - Input/output examples
   - Style examples
   - Format examples

5. SPECIFY OUTPUT FORMAT: Tell the AI how to structure the response
   - JSON, markdown, bullet points
   - Step-by-step instructions
   - Table format

6. DEFINE TONE: Set the right voice
   - Professional, casual, technical
   - Formal, friendly, persuasive

7. ITERATE: Refine your prompt based on results
   - Start simple, add details
   - Edit and adjust components
        """)
        print("=" * 70)
    
    def run(self):
        """Main application loop"""
        self.clear_screen()
        self.display_header()
        print("Welcome! Build better prompts with this interactive tool.\n")
        
        while True:
            self.display_menu()
            choice = input("\nSelect an option (1-9): ").strip()
            
            if choice == "1":
                self.start_new_prompt()
            elif choice == "2":
                self.load_from_file()
            elif choice == "3":
                self.view_current_prompt()
            elif choice == "4":
                self.edit_components()
            elif choice == "5":
                self.display_final_prompt()
            elif choice == "6":
                self.save_to_file()
            elif choice == "7":
                self.clear_all()
            elif choice == "8":
                self.show_help()
            elif choice == "9":
                print("\n👋 Thanks for using Prompt Builder! Goodbye!")
                break
            else:
                print("❌ Invalid option. Please try again.")
            
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    builder = PromptBuilder()
    try:
        builder.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)