from src.notation.equation import Equation
from src.constants import START_EQUATION, LINEBREAK, FILENAME


class LatexExporter:
    @staticmethod
    def createLatex(title:str, equations:list[Equation], filename:str = FILENAME) -> None:
        """Generate a LaTeX document containing mathematical equations.
        This function creates a .tex file with a formatted LaTeX document that displays
        a collection of equations, starting with an initial equation and followed by
        calculated derivative equations.

        Args:
            title (str): The title of the LaTeX document.
            equations (list[Equation]): A list of Equation objects representing the
                calculated derivatives or related equations to be included in the document.
            filename (str, optional): The name of the output .tex file (without extension).
                The file will be created as "{filename}.tex" in the current working directory.
        """
        
        content = [
            "\\documentclass{article}",
            "\\usepackage[utf8]{inputenc}",
            "\\usepackage{amsmath}",
            "\\usepackage[margin=1in]{geometry}",
            "\\usepackage[dvipsnames]{xcolor}",
            "\\allowdisplaybreaks",
            "\\begin{document}",
            f"\\section*{{{title}}}",
            "\\begin{align*}"
        ]

        # Include the starting equation y=f(x)
        content.append(f"   {START_EQUATION} {LINEBREAK}")

        # Include the calculated equations
        for i, equation in enumerate(equations):
            content.append(f"   {equation} {LINEBREAK}")
            # Start a new block every 20 equations, never after the first
            # or the last one.
            if 0 < i < len(equations) - 1 and i % 20 == 0:
                content += ["\\end{align*}", "\\begin{align*}"]

        content += ["\\end{align*}", "\\end{document}"]

        # Explicit UTF-8 avoids the file being written with the platform's
        # default encoding (e.g. cp1252 on some Windows locales), which
        # could otherwise mis-encode non-ASCII LaTeX content.
        with open(f"{filename}.tex", 'w', encoding='utf-8') as outFile:
            outFile.write("\n".join(content))