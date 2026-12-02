import src.constants as constants


def generateVectorFlags(modes:str, choice:str) -> str:
    """
    Build the per-step vector/scalar flags for a mode string.

    Args:
        modes (str): Mode string of 't' and 'a', outermost step first.
        choice (str): constants.VECTOR (all steps vector), constants.SCALAR
                    (all steps scalar) or constants.REDUNDANT (vector up to and
                    including the first adjoint, reading left to right, then
                    scalar). Any other value is treated as constants.VECTOR.

    Returns:
        str: One flag per mode, in the same order as modes.
             Example: modes "att" with REDUNDANT gives "vss".
    """
    adjointSeen = False
    vectorFlags = ""

    if choice == constants.SCALAR:
        return constants.SCALAR * len(modes)

    if choice == constants.REDUNDANT:
        for mode in modes:
            if adjointSeen:
                vectorFlags += constants.SCALAR
            else:
                vectorFlags += constants.VECTOR

            if mode == constants.ADJOINT and not adjointSeen:
                adjointSeen = True

        return vectorFlags
    
    return constants.VECTOR * len(modes)