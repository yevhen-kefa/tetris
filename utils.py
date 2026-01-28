from copy import deepcopy

def lire_polys(fichier):
    """Reads polyominoes from a file."""
    resultat = []
    piece_actuelle = []
    try:
        with open(fichier, "r") as f:
            contenu = f.readlines()
            for i in range(len(contenu)):
                ligne_piece = []
                if '+' in contenu[i]:
                    for c in contenu[i].replace('\n', ''):
                        if c == '+':
                            ligne_piece.append(1)
                        elif c == ' ':
                            ligne_piece.append(0)
                    piece_actuelle.append(ligne_piece)
                elif '+' not in contenu[i] and piece_actuelle:
                    resultat.append(piece_actuelle)
                    piece_actuelle = list()
            if piece_actuelle:
                resultat.append(piece_actuelle)
    except FileNotFoundError:
        print(f"File {fichier} not found. Using default square.")
        return [[[1, 1], [1, 1]]]

    # Size normalization
    max_val = 0
    for pieces in resultat:
        val_temp = max(len(sous_piece) for sous_piece in pieces)
        if max_val < val_temp:
            max_val = val_temp
        for sous_piece in pieces:
            while len(sous_piece) < max_val:
                sous_piece.append(0)
        while len(pieces) < max_val:
            pieces.append([0]*max_val)
            if len(pieces) < max_val:
                pieces.insert(0,[0]*max_val)
    return resultat

def new_fig(shape, color_index):
    """Creates a new figure with the specified color."""
    fig = deepcopy(shape)
    for row in range(len(shape)):
        for col in range(len(shape[0])):
            if shape[row][col] == 1:
                fig[row][col] = color_index
    return fig

def rotate_matrix(current_figure):
    """Rotates the matrix by 90 degrees."""
    n = len(current_figure)
    for i in range(n):
        for j in range(i, n):
            current_figure[i][j], current_figure[j][i] = current_figure[j][i], current_figure[i][j]
    for i in range(n):
        current_figure[i].reverse()