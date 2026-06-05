import re
import language_tool_python


def init_tool():
    try:
        return language_tool_python.LanguageTool('en-US')
    except Exception:
        return None


tool = init_tool()


def split_sentences(text):
    sentence_pattern = re.compile(r'([^.!?]*[.!?]+)|([^.!?]+$)', re.MULTILINE)
    sentences = []

    for match in sentence_pattern.finditer(text):
        sentence = match.group(0).strip()
        if sentence:
            sentences.append({
                "text": sentence,
                "start": match.start(),
                "end": match.end()
            })

    return sentences


def correct_text_iteratively(text, max_passes=5):
    if tool is None:
        return text

    current = text
    for _ in range(max_passes):
        try:
            matches = tool.check(current)
            corrected = language_tool_python.utils.correct(current, matches)
        except Exception:
            break

        if corrected == current:
            break
        current = corrected

    return current


def analyze_text(text):
    if not text or not text.strip():
        return {
            "corrected_text": "",
            "errors": [],
            "sentence_reports": [],
            "word_count": 0,
            "sentence_count": 0,
            "error_count": 0,
            "score": 100.0,
            "message": "No text provided."
        }

    if tool is None:
        return {
            "corrected_text": text,
            "errors": [],
            "sentence_reports": [],
            "word_count": len(text.split()),
            "sentence_count": len(split_sentences(text)),
            "error_count": 0,
            "score": 0.0,
            "message": "LanguageTool is not available."
        }

    try:
        matches = tool.check(text)
    except Exception as error:
        return {
            "corrected_text": text,
            "errors": [],
            "sentence_reports": [],
            "word_count": len(text.split()),
            "sentence_count": len(split_sentences(text)),
            "error_count": 0,
            "score": 0.0,
            "message": f"Grammar check failed: {error}"
        }

    corrected_text = correct_text_iteratively(text)

    errors = []
    for match in matches:
        try:
            error_text = text[match.offset: match.offset + match.error_length]
        except Exception:
            error_text = "Unknown"

        errors.append({
            "message": str(match.message),
            "error": error_text,
            "suggestion": ", ".join(match.replacements[:3]) if match.replacements else "No suggestion"
        })

    sentence_reports = []
    sentences = split_sentences(text)

    for sentence_info in sentences:
        sentence_text = sentence_info["text"]
        corrected_sentence = correct_text_iteratively(sentence_text)

        try:
            sentence_matches = tool.check(sentence_text)
        except Exception:
            sentence_matches = []

        sentence_errors = []
        for match in sentence_matches:
            try:
                error_text = sentence_text[match.offset: match.offset + match.error_length]
            except Exception:
                error_text = "Unknown"

            sentence_errors.append({
                "message": str(match.message),
                "error": error_text,
                "suggestion": ", ".join(match.replacements[:3]) if match.replacements else "No suggestion"
            })

        sentence_reports.append({
            "sentence": sentence_text,
            "corrected": corrected_sentence,
            "errors": sentence_errors
        })

    total_words = len(text.split())
    total_sentences = len(sentences)
    total_errors = len(matches)
    score = round(
        max(
            0,
            ((total_words - total_errors) / max(total_words, 1)) * 100
        ),
        2
    )

    return {
        "corrected_text": corrected_text,
        "errors": errors,
        "sentence_reports": sentence_reports,
        "word_count": total_words,
        "sentence_count": total_sentences,
        "error_count": total_errors,
        "score": score,
        "message": "Grammar check completed."
    }
