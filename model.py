from transformers import pipeline

# load sentiment analysis and summarisation models
sentiment_pipeline = pipeline('sentiment-analysis', 
                              model='cardiffnlp/twitter-roberta-base-sentiment')
summariser_pipeline = pipeline('summarization',
                               model = 'sshleifer/distilbart-cnn-6-6')

# define label mapping for sentiment anaylsis
label_map = {
    'LABEL_0': 'negative',
    'LABEL_1': 'neutral',
    'LABEL_2': 'positive'
}

def perform_analysis(text, max_length, min_length):
    # sentiment anaylsis
    sentiment_output = sentiment_pipeline(text)[0]
    sentiment_label = label_map[sentiment_output['label']]
    sentiment_score = sentiment_output['score']

    # summarisation
    summarisation_output = summariser_pipeline(text, max_length = max_length, min_length = min_length)[0]['summary_text']

    analysis_output = {
        'sentiment': sentiment_label,
        'sentiment_score': sentiment_score,
        'summarised': summarisation_output
    }
    return analysis_output
