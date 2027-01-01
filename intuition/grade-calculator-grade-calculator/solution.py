import numpy as np
def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    scores_arr = np.asarray(scores)
    weights_arr = np.asarray(weights)
    weights_arr = weights_arr / np.sum(weights)

    return scores_arr @ weights_arr.T