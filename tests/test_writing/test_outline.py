"""Tests for outline generator and LaTeX export."""

from hydrolab.writing.outline_generator import OutlineGenerator
from hydrolab.writing.section_writer import SectionWriter
from hydrolab.writing.latex_export import LaTeXExporter


class TestOutlineGenerator:
    def test_generate_default(self):
        gen = OutlineGenerator()
        sections = gen.generate("Water quality prediction in rivers")
        assert len(sections) == 5
        assert sections[0].title == "Introduction"
        assert "Water quality prediction" in sections[0].description

    def test_generate_hydraulic(self):
        gen = OutlineGenerator()
        sections = gen.generate("Hydraulic flow in pipe networks")
        assert sections[1].title == "Theoretical Background"

    def test_generate_custom_count(self):
        gen = OutlineGenerator()
        sections = gen.generate("Topic", n_sections=3)
        assert len(sections) == 3

    def test_generate_explicit_template(self):
        gen = OutlineGenerator()
        sections = gen.generate("Any topic", template="hydraulic")
        assert sections[1].title == "Theoretical Background"

    def test_list_templates(self):
        gen = OutlineGenerator()
        templates = gen.list_templates()
        assert "default" in templates
        assert "hydraulic" in templates

    def test_subsections(self):
        gen = OutlineGenerator()
        sections = gen.generate("Test topic")
        for s in sections:
            assert len(s.subsections) > 0


class TestSectionWriter:
    def test_write_section(self):
        gen = OutlineGenerator()
        sections = gen.generate("Water flow modeling")
        writer = SectionWriter()
        content = writer.write_section(sections[0])
        assert "## Introduction" in content

    def test_write_with_data(self):
        gen = OutlineGenerator()
        sections = gen.generate("Test")
        writer = SectionWriter()
        content = writer.write_section(sections[0], data_summary="RMSE = 0.05")
        assert "RMSE = 0.05" in content

    def test_write_all(self):
        gen = OutlineGenerator()
        sections = gen.generate("Test")
        writer = SectionWriter()
        doc = writer.write_all(sections, "My Paper Title")
        assert "# My Paper Title" in doc


class TestLaTeXExporter:
    def test_export(self):
        gen = OutlineGenerator()
        sections = gen.generate("Water network optimization")
        exporter = LaTeXExporter()
        latex = exporter.export(sections, "Water Network Paper", "Lei X.")
        assert "\\documentclass{article}" in latex
        assert "\\begin{document}" in latex
        assert "\\end{document}" in latex
        assert "\\maketitle" in latex
        assert "\\section{Introduction}" in latex

    def test_escape_special(self):
        exporter = LaTeXExporter()
        assert exporter._escape("a & b") == "a \\& b"
        assert exporter._escape("50%") == "50\\%"
