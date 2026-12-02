import src.constants as constants


class TitleGenerator:
    @staticmethod
    def generateTitle(modes:str, vectorFlags:str):
        """
        Generate a title string based on the provided modes.

        Args:
            modes (str): A string containing mode characters where:
                            - 't' represents "Tangent" mode
                            - 'a' represents "Adjoint" mode
            vectorFlags (str): One flag per mode, in the same order:
                            - 'v' prefixes the mode with "Vector"
                            - 's' prefixes the mode with "Scalar"

        Returns:
            str: A title string with the prefixed mode names joined by " over ".
                    Example: "Vector Adjoint over Scalar Tangent"
        """
        content:list[str] = []

        for i, char in enumerate(modes):
            current = ""
            if vectorFlags[i] == constants.VECTOR:
                current += "Vector "
            elif vectorFlags[i] == constants.SCALAR:
                current += "Scalar "

            if char == constants.TANGENT:
                current += "Tangent"
            elif char == constants.ADJOINT:
                current += "Adjoint"

            content.append(current)

        title:str = " over ".join(content)

        return title