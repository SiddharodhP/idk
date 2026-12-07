def minimax(total, is_ai_turn, alpha, beta):
    if total >= 20:
        if is_ai_turn:
            return -1
        else:
            return 1
    if is_ai_turn:
        best = -1000
    else:
        best = 1000
    for i in range(1, 4):
        score = minimax(total + i, not is_ai_turn, alpha, beta)
        if is_ai_turn:
            best = max(best, score)
            alpha = max(alpha, score)
        else:
            best = min(best, score)
            beta = min(beta, score)
        if beta <= alpha:
            break
    return best

total = 0
while total < 20:
    move = int(input("Enter your move (1, 2, or 3): "))
    while move < 1 or move > 3:
        move = int(input("Invalid move. Enter 1, 2, or 3: "))
    total += move
    print("Total after your move: %d" % total)
    if total >= 20:
        print("You win!")
        break
    best_score = -1000
    best_move = 1
    for i in range(1, 4):
        score = minimax(total + i, False, -1000, 1000)
        if score >= best_score:
            best_score = score
            best_move = i
    total += best_move
    print("AI adds %d. Total is %d" % (best_move, total))
    if total >= 20:
        print("AI wins!")
