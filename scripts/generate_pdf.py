#!/usr/bin/env python3
"""
PDF Generator for FinTech Trends Briefs
Converts Markdown newsletter to professional PDF format
"""

import subprocess
import sys
from pathlib import Path
from datetime import datetime
import argparse
import json

class PDFGenerator:
    def __init__(self, templates_dir="../templates"):
        self.templates_dir = Path(templates_dir)
        self.pdf_config = self.templates_dir / "pdf_config.yaml"
        self.language_config_path = self.templates_dir / "language_config.json"

        # Load language configuration
        if self.language_config_path.exists():
            with open(self.language_config_path, 'r', encoding='utf-8') as f:
                self.language_config = json.load(f)
        else:
            self.language_config = None

    def check_pandoc_installed(self):
        """Check if Pandoc is installed"""
        try:
            result = subprocess.run(
                ["pandoc", "--version"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                version = result.stdout.split('\n')[0]
                print(f"✅ {version}")
                return True
        except FileNotFoundError:
            print("❌ Pandoc not found")
            return False

    def check_latex_installed(self):
        """Check if LaTeX is installed (needed for PDF generation)"""
        try:
            result = subprocess.run(
                ["pdflatex", "--version"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                print("✅ LaTeX (pdflatex) installed")
                return True
        except FileNotFoundError:
            print("❌ LaTeX not found")
            print("   Install: brew install basictex (macOS) or apt-get install texlive (Linux)")
            return False

    def detect_language(self, markdown_file):
        """
        Detect language of markdown file from filename or content

        Args:
            markdown_file: Path to markdown file

        Returns:
            Language code ('en' or 'zh-TW')
        """
        filename = Path(markdown_file).name

        # Check filename pattern
        if '_zh-TW' in filename or '_zh_TW' in filename:
            return 'zh-TW'
        if '_en' in filename:
            return 'en'

        # Check first few lines of content for Chinese characters
        try:
            with open(markdown_file, 'r', encoding='utf-8') as f:
                content = f.read(500)  # Read first 500 chars
                # Count Chinese characters
                chinese_chars = sum(1 for char in content if '\u4e00' <= char <= '\u9fff')
                if chinese_chars > 20:  # If >20 Chinese characters, assume Chinese
                    return 'zh-TW'
        except:
            pass

        # Default to English
        return 'en'

    def get_pdf_config_for_language(self, language):
        """Get appropriate PDF config file for language"""
        if not self.language_config:
            return self.pdf_config

        lang_info = self.language_config['supported_languages'].get(language)
        if lang_info:
            config_file = self.templates_dir / lang_info['pdf_config']
            if config_file.exists():
                return config_file

        return self.pdf_config

    def generate_pdf(self, markdown_file, output_file=None, use_config=True, language=None):
        """
        Generate PDF from Markdown file

        Args:
            markdown_file: Path to input Markdown file
            output_file: Path to output PDF file (default: same name as input)
            use_config: Whether to use pdf_config.yaml settings
            language: Language code ('en' or 'zh-TW'), auto-detected if None
        """
        markdown_path = Path(markdown_file)

        if not markdown_path.exists():
            print(f"❌ Error: Markdown file not found: {markdown_file}")
            return False

        # Detect language if not specified
        if language is None:
            language = self.detect_language(markdown_path)

        lang_name = self.language_config['supported_languages'][language]['name'] if self.language_config else language
        print(f"🌐 Detected language: {lang_name} ({language})")

        # Default output file
        if output_file is None:
            output_file = markdown_path.with_suffix('.pdf')

        print(f"\n📄 Generating PDF from: {markdown_path.name}")
        print(f"💾 Output: {output_file}")

        # Get appropriate config for language
        config_file = self.get_pdf_config_for_language(language) if use_config else None

        # Build pandoc command
        # Use XeLaTeX for Chinese support (better Unicode handling)
        pdf_engine = "xelatex" if language == "zh-TW" else "pdflatex"

        cmd = [
            "pandoc",
            str(markdown_path),
            "-o", str(output_file),
            f"--pdf-engine={pdf_engine}"
        ]

        # Add configuration if requested
        if use_config and config_file and config_file.exists():
            cmd.extend(["--metadata-file", str(config_file)])
            print(f"⚙️  Using config: {config_file.name}")
            print(f"📝 PDF engine: {pdf_engine}")
        else:
            # Minimal default settings
            cmd.extend([
                "--toc",
                "--number-sections",
                "-V", "geometry:margin=1in",
                "-V", "fontsize=11pt"
            ])
            if language == "zh-TW":
                cmd.extend(["-V", "CJKmainfont=Noto Sans CJK TC"])

        # Execute conversion
        try:
            print("\n🔄 Converting...")
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True
            )

            print(f"✅ PDF generated successfully: {output_file}")
            print(f"📊 File size: {Path(output_file).stat().st_size / 1024:.1f} KB")
            return True

        except subprocess.CalledProcessError as e:
            print(f"❌ Error generating PDF:")
            print(e.stderr)
            return False
        except Exception as e:
            print(f"❌ Unexpected error: {str(e)}")
            return False

    def generate_preview(self, markdown_file):
        """Generate HTML preview (faster than PDF for quick checks)"""
        markdown_path = Path(markdown_file)
        output_file = markdown_path.with_suffix('.html')

        print(f"\n🌐 Generating HTML preview...")

        cmd = [
            "pandoc",
            str(markdown_path),
            "-o", str(output_file),
            "--standalone",
            "--css=https://cdn.jsdelivr.net/npm/github-markdown-css/github-markdown.min.css",
            "--toc"
        ]

        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"✅ HTML preview: {output_file}")

            # Open in browser (macOS)
            subprocess.run(["open", str(output_file)], check=False)
            return True
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return False

def main():
    parser = argparse.ArgumentParser(
        description="Generate PDF from FinTech Trends Brief Markdown"
    )
    parser.add_argument(
        "markdown_file",
        help="Path to Markdown file to convert"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output PDF file path (default: same as input with .pdf extension)"
    )
    parser.add_argument(
        "--no-config",
        action="store_true",
        help="Don't use pdf_config.yaml (use minimal settings)"
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Generate HTML preview instead of PDF (faster)"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check if required tools are installed"
    )
    parser.add_argument(
        "--language", "-l",
        choices=["en", "zh-TW"],
        help="Language for PDF generation (auto-detected if not specified)"
    )

    args = parser.parse_args()

    generator = PDFGenerator()

    # Check installation
    if args.check or not Path(args.markdown_file).exists():
        print("\n🔍 Checking required tools...\n")
        pandoc_ok = generator.check_pandoc_installed()
        latex_ok = generator.check_latex_installed()

        if not pandoc_ok or not latex_ok:
            print("\n⚠️  Some tools are missing. See installation instructions below.")
            print("\n📚 Installation Guide:")
            print("\n  macOS:")
            print("    brew install pandoc")
            print("    brew install basictex")
            print("\n  Linux (Ubuntu/Debian):")
            print("    sudo apt-get install pandoc texlive-latex-base texlive-fonts-recommended")
            print("\n  Windows:")
            print("    Download from: https://pandoc.org/installing.html")
            print("    Download MiKTeX: https://miktex.org/download")
            sys.exit(1)

        print("\n✅ All tools installed!\n")
        if args.check:
            sys.exit(0)

    # Generate preview or PDF
    if args.preview:
        generator.generate_preview(args.markdown_file)
    else:
        generator.generate_pdf(
            args.markdown_file,
            args.output,
            use_config=not args.no_config,
            language=args.language
        )

if __name__ == "__main__":
    main()
