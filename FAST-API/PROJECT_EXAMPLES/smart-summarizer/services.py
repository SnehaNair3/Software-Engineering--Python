# Summarization business logic
# This file handles the actual summarization logic.
# For now, we are implementing a simple extractive-style mock summarizer. It doesn't use an actual AI model.


# 1. content.strip()
	# • Removes any leading or trailing whitespace (spaces, tabs, newlines) from the text before splitting, preventing empty items at the start or end of your final list.

#2. re.split(pattern, string)
	# • Uses Python's regular expression (re) module to break the cleaned string into a list wherever the pattern matches.

# 3. r'(?<=[.!?])\s+' (The Regular Expression)
# 	• r'...' (Raw string): Tells Python to treat backslashes literally so regex symbols like \s work properly.
# 	• (?<=[.!?]) (Positive lookbehind): Checks that the space is immediately preceded by a period (.), exclamation mark (!), or question mark (?). Because it is a "lookbehind," Python splits after the punctuation rather than deleting it.
# 	• \s+ (One or more whitespace characters): Matches the spaces, tabs, or newlines separating one sentence from the next.



import re


def summarize_text(content: str, summary_type: str, max_length: int):

    # Split the content into sentences
    sentences=re.split(r'(?<=[.!?])\s+',content.strip())

    selected_sentences=[]

    word_count=0

    for sentence in sentences:
        sentence_words=sentence.split()

        if word_count + len(sentence_words) > max_length:
            break

        selected_sentences.append(sentence)

        word_count+=len(sentence_words)

    if not selected_sentences:
        selected_sentences=[sentences[0]]  

    # Generate summary based on summary type
    if summary_type == "bullet_points":

        summary="\n".join([f"• bullet_points{sentence}" for sentence in selected_sentences])    

    else:
        summary=" ".join(selected_sentences)    

    return summary     



# What happens here?
# 1. We receive the document content.
# 2. Split the content into individual sentences.
# 3. Select sentences until the maximum word limit is reached.
# 4. Format the output as either a paragraph or bullet points.
# 5. Return the summary.


# Note: This is a simplified demonstration. If the first sentence exceeds the maximum length, it is still returned. A production implementation should handle that case explicitly.
