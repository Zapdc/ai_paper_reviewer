# AI Research Paper Reviewer

An AI-powered tool for reviewing research papers, checking grammar and style, detecting plagiarism, and summarizing contributions and limitations.

## Features

- **PDF Text Extraction**: Extract text from research paper PDFs
- **Grammar & Style Checking**: AI-powered grammar and style analysis
- **Plagiarism Detection**: Local corpus-based similarity checking
- **Paper Summarization**: Extract main contributions and limitations
- **Reference Validation**: Cross-check references with Semantic Scholar
- **Zotero Integration**: Look up papers in your Zotero library

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# Optional: OpenAI API for enhanced grammar checking and summarization
OPENAI_API_KEY=your_openai_api_key_here

# Required for Hugging Face features: Get free token from https://huggingface.co/settings/tokens
HF_TOKEN=your_huggingface_token_here

# Optional: Zotero integration
ZOTERO_USER_ID=your_zotero_user_id
ZOTERO_API_KEY=your_zotero_api_key

# Optional: Feature flags
USE_OPENAI_FOR_GRAMMAR=false
USE_OPENAI_FOR_SUMMARY=false
USE_HF_FOR_GRAMMAR=true
USE_HF_FOR_SUMMARY=true
```

### 3. Hugging Face Token Setup

1. Go to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Create a new token (free)
3. Add it to your `.env` file as `HF_TOKEN=your_token_here`

**Note**: Without a valid HF_TOKEN, Hugging Face features will automatically fall back to local processing.

### 4. Local Corpus Setup (for plagiarism detection)

Place PDF or text files in the `data/corpus/` directory to build a local plagiarism detection corpus.

## Usage

### Streamlit App

```bash
streamlit run app_streamlit.py
```

### Command Line

```bash
python test_quality_metrics.py
```

## API Features

### Hugging Face Integration

- **Grammar Checking**: Uses GPT-2 for AI-powered grammar analysis
- **Summarization**: Uses DistilBART for paper summarization
- **Fallback**: Automatically falls back to local processing if API fails

### OpenAI Integration

- **Enhanced Grammar**: More sophisticated grammar and style analysis
- **Better Summaries**: Improved contribution and limitation extraction

## Troubleshooting

### Hugging Face API Issues

If you see "Hugging Face API failed" errors:

1. **Check your token**: Ensure `HF_TOKEN` is set correctly in `.env`
2. **Token validity**: Verify your token at [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
3. **Rate limits**: Free tokens have rate limits; paid tokens have higher limits
4. **Fallback**: The app will automatically use local processing if the API fails

### Common Error Messages

- **"401 Unauthorized"**: Invalid or expired HF_TOKEN
- **"429 Rate Limit"**: API rate limit exceeded
- **"Model not found"**: The specified model is unavailable

## Architecture

- **Frontend**: Streamlit web interface
- **Backend**: Python with modular design
- **AI Services**: Hugging Face (free) + OpenAI (paid)
- **Local Processing**: Fallback algorithms for offline use
- **Data Storage**: Local file system for corpus and caching

## Contributing

Feel free to submit issues and enhancement requests!
