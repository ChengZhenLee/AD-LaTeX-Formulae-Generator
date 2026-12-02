"""Interactive command-line entry point for the AD formulae generator.

Prompts the user for a sequence of differentiation modes (Tangent/Adjoint)
and a vectorization choice (all vector, redundancy-free or all scalar),
computes the resulting derivative equations, and writes them to a LaTeX
file. Run via `python main.py` (or `run_tool.sh` / `run_tool.bat`).
"""

from src.DerivativeComputer import DerivativeComputer
from src.utils.LatexExporter import LatexExporter
from src.utils.TitleGenerator import TitleGenerator
from src.utils.generateVectorFlags import generateVectorFlags
from src.notation.equation import Equation
import src.constants as constants


def runTool():
    print("======================================")
    print("   AD DERIVATIVE FORMULAE GENERATOR   ")
    print("======================================")

    while (True):
        userInput:str = input("Enter derivative modes (e.g. 'taa' for Tangent over Adjoint over Adjoint) " \
        "or press 'e' to exit: \n")
        inputModes = userInput.lower().strip()

        if inputModes == constants.EXIT:
            break

        # Only accept strings made up of 't' (Tangent) and 'a' (Adjoint);
        # each character is one differentiation step, applied right-to-left.
        if inputModes and all(char in (constants.TANGENT, constants.ADJOINT) for char in inputModes):
            choice:str = input("Vectorization: [v] all vector (default), [r]edundancy-free, [s] all scalar: \n").lower().strip() or "v"
            
            if choice == constants.EXIT:
                break
    
            if choice not in (constants.VECTOR, constants.SCALAR, constants.REDUNDANT):
                print(f"Error: choose '{constants.REDUNDANT}', '{constants.VECTOR}' or '{constants.SCALAR}'")
                print()
                continue

            vectorFlags:str = generateVectorFlags(inputModes, choice)
            equations:list[Equation] = DerivativeComputer.computeDerivative(inputModes, vectorFlags, [])
            title:str = TitleGenerator.generateTitle(inputModes, vectorFlags)
            LatexExporter.createLatex(title, equations, constants.FILENAME)
            print(f"LaTeX file generated as {constants.FILENAME}.tex")
        else:
            print("Error: Use only 't' (Tangent) or 'a' (Adjoint), or 'e' to exit")

        print()


if __name__ == "__main__":
    runTool()