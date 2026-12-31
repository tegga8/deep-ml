import math
def importance(times_in_doc, docs_with_word, total_docs):
    # times_in_doc: how often this document uses the word
    # docs_with_word: how many documents in the library use it
    # total_docs: how many documents the library has
    # return how important the word is to this document
    prob_indoc = docs_with_word/total_docs
    information_indoc = -1  * math.log(prob_indoc)
    return times_in_doc*information_indoc
 