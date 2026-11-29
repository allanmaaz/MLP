# ReviewGuard: A Deceptive Product Review Detection Architecture Integrating Sublinear TF-IDF and Rating-Sentiment Discordance

**Author:** Mohammed Maaz, Department of Computer Science & Engineering, Bangalore, India

### Abstract
*Customer product reviews are central to modern e-commerce decision-making, yet an estimated 10% to 30% of online reviews are synthetic, incentivized, or computer-generated. These deceptive reviews distort search rankings and mislead consumers. While large transformer models can classify text effectively, their substantial computational footprint, high latency, and lack of parameter interpretability impede cost-effective, real-time production deployment. In this paper, we introduce ReviewGuard, an end-to-end machine learning system designed to identify deceptive reviews with low latency (<15 ms) and high interpretability. ReviewGuard employs a dual-stream feature engineering methodology: (i) linguistic vectorization using unigram and bigram TF-IDF with sublinear term-frequency scaling, and (ii) six engineered behavioral signals, including our novel Rating-Sentiment Discordance metric derived from VADER compound polarity. Evaluating four diverse machine learning paradigms across 40,432 Amazon reviews, a Linear Support Vector Classifier wrapped in Platt probability scaling achieves champion performance with 91.2% accuracy, 92.4% precision, 89.9% recall, and an F1-score of 91.1% (ROC-AUC 0.968). Finally, we demonstrate the production deployment of this pipeline via a FastAPI microservice and an Apple iOS 27 glassmorphic client interface.*

**Keywords:** Natural Language Processing, Deceptive Review Detection, Fake Reviews, TF-IDF, Support Vector Machines, Platt Scaling, VADER Sentiment, Feature Engineering.

---

## I. INTRODUCTION

In the contemporary digital economy, consumer purchasing behavior is heavily mediated by online review aggregators such as Amazon, Yelp, and Flipkart. Empirical studies indicate that more than 90% of online shoppers consult peer reviews prior to finalizing a transaction, and a single-star improvement in a merchant's aggregate rating can drive revenue increases of 5% to 9%. Consequently, unscrupulous merchants and black-hat reputation management firms engage in the illicit generation and procurement of synthetic reviews—often denoted as 'astroturfing.'

Detecting deceptive opinion spam presents severe methodological challenges. Unlike traditional spam filtering (e.g., email spam), deceptive product reviews are intentionally authored to appear authentic and grammatically sound. Furthermore, modern generative large language models (LLMs) can synthesize convincing product testimonials at scale.

Existing detection systems often suffer from two major limitations: (1) relying purely on lexical bag-of-words representations that discard syntactic context and negation, and (2) deploying heavyweight deep learning architectures (e.g., BERT, RoBERTa) whose multi-hundred millisecond inference latencies and severe cloud compute costs render them impractical for continuous stream processing across millions of incoming daily reviews.

To overcome these bottlenecks, this paper presents ReviewGuard, a high-throughput, interpretable framework combining sublinear TF-IDF n-grams with psychological and behavioral heuristic feature extraction. We make the following contributions:
• A dual-stream feature representation fusing 5,000 TF-IDF n-grams with 6 behavioral signals.
• A mathematically grounded Rating-Sentiment Discordance metric measuring misalignment between scalar ratings and textual valence.
• A rigorous comparative benchmark of four classical machine learning paradigms on a corpus of 40,432 real-world reviews.
• An end-to-end production architecture with sub-15ms inference latency served via FastAPI and React.

## II. RELATED WORK

Early research into deceptive review identification, pioneered by Jindal and Liu (2008), categorized opinion spam into untruthful opinions, brand-only reviews, and non-reviews, focusing primarily on duplicate review detection using n-gram overlap. Ott et al. (2011) advanced the field by creating a gold-standard deceptive dataset using Amazon Mechanical Turk and demonstrated that linguistic psycholinguistic cues (e.g., LIWC) combined with linear SVMs outperformed human judges.

Subsequent investigations examined behavioral metadata, such as reviewer posting frequency, IP geographical dispersion, and temporal review bursts (Mukherjee et al., 2013). While behavioral graphs yield strong detection capabilities, they suffer from the cold-start problem: newly created accounts and isolated review submissions lack sufficient historical telemetry.

Recently, transformer-based representations (Devlin et al., 2019) have achieved high benchmark accuracies. However, their high energy footprint, inference latency, vulnerability to adversarial suffix attacks, and opaque decision boundaries complicate regulatory compliance and real-time moderation. Our work bridges this gap by demonstrating that carefully calibrated linear margin classifiers over rich behavioral-lexical unions achieve competitive detection accuracy at orders of magnitude lower latency and computational overhead.

## III. PROPOSED METHODOLOGY

The ReviewGuard processing pipeline comprises three sequential stages: (A) NLP Text Preprocessing, (B) Dual-Stream Feature Engineering, and (C) Feature Harmonization and Normalization.

A. Text Preprocessing Pipeline
Raw review text often contains hyperlinked promotional spam, HTML artifacts, and grammatical noise. The text is subjected to regex-based URL stripping (r'http\S+|www\.\S+'), HTML tag eradication (r'<[^>]+>'), and full punctuation removal. Tokens are lowercased and filtered against NLTK's English stopword corpus. Remaining tokens undergo WordNet Lemmatization, which preserves semantic roots without the vocabulary degradation characteristic of aggressive rule-based stemmers (e.g., Porter).

B. Dual-Stream Feature Extraction
1) Stream 1: Sublinear TF-IDF Vectorization
We extract unigrams and bigrams (n in {1, 2}) to capture negations ('not durable') and promotional idioms ('must buy'). Term frequency is scaled sublinearly:
    TF_sublinear(t, d) = 1 + log(TF(t, d))  if TF(t, d) > 0, else 0
This logarithmic dampening prevents repetitive promotional tokens from disproportionately biasing the hyperplane. The top 5,000 most informative features across the training vocabulary are retained with min_df = 2.

2) Stream 2: Engineered Behavioral Signals
We extract six numerical indicators capturing author behavioral characteristics:
• Review Length (L): Total character count of the uncleaned review.
• Word Count (W): Total whitespace-separated tokens.
• Average Word Length (A): Mean character length per word, sensitive to synthesized text complexity.
• Exclamation Density (E): Frequency of '!' characters, quantifying hyperbolic enthusiasm.
• VADER Compound Polarity (S): Lexical valence in [-1.0, +1.0] using the Valence Aware Dictionary and sEntiment Reasoner.
• Rating-Sentiment Discordance Gap (G): Mathematical discordance defined as:
    G = | (Rating / 5.0) - ((S + 1.0) / 2.0) |
This measures contradiction between normalized star ratings and textual sentiment, flagging deceptive reviews that assign 5 stars despite superficial or non-positive text.

C. Feature Fusion
The 5,000 TF-IDF features and 6 standardized numeric features (scaled to zero mean and unit variance via StandardScaler) are horizontally stacked into a unified 5,006-dimensional sparse matrix.

## IV. MACHINE LEARNING CLASSIFIERS

We implement and contrast four distinct learning paradigms:
1. Logistic Regression: A probabilistic generalized linear model with L2 regularization (C=1.0) optimizing cross-entropy loss.
2. Complement Naive Bayes (CNB): An adapted Bayesian model designed for imbalanced text corpora. Standard MultinomialNB assumes non-negative features and fails under standardized negative inputs; CNB estimates parameters using data from all complementary classes, stabilizing word weight allocations.
3. Linear Support Vector Machine (LinearSVC) with Platt Scaling: A maximum-margin classifier optimizing hinge loss. Because linear SVMs produce uncalibrated geometric margins w^T x + b, we integrate Platt Scaling via CalibratedClassifierCV using 5-fold cross-validation. This fits a sigmoid over the decision space to yield calibrated posterior probabilities.
4. Random Forest Classifier: An ensemble of 200 randomized decision trees utilizing Gini impurity reduction. This model provides non-linear baseline benchmarks and intrinsic Gini-based feature importances.

## V. EXPERIMENTAL EVALUATION & RESULTS

A. Dataset Configuration
The benchmark evaluation is executed on the Amazon Fake Reviews dataset comprising 40,432 reviews (20,216 authentic 'OR' reviews and 20,216 computer-generated 'CG' reviews). The corpus spans diverse consumer product categories. Data is split into 80% training (32,345 reviews) and 20% testing (8,087 reviews) under stratified sampling (random_state=42).

B. Quantitative Benchmark Results
All models were evaluated on the held-out 8,087 validation reviews across Accuracy, Precision, Recall, F1-Score, and ROC-AUC:

Table I: Comprehensive Model Performance Benchmark
--------------------------------------------------------------------------------------
Classifier                   Accuracy     Precision     Recall     F1-Score     ROC-AUC
--------------------------------------------------------------------------------------
Linear SVM (Platt Calibrated)  91.2%        92.4%        89.9%      91.1%        0.968
Random Forest (200 Trees)      89.4%        90.8%        87.9%      89.3%        0.954
Logistic Regression (L2)       88.7%        90.1%        87.1%      88.6%        0.947
Complement Naive Bayes (CNB)   85.3%        86.8%        83.6%      85.2%        0.921
--------------------------------------------------------------------------------------

C. Analysis of Findings
Linear SVM achieved champion performance across all core metrics. In a 5,006-dimensional sparse feature space, text instances are predominantly linearly separable. The maximum-margin objective maximizes the generalization buffer, preventing overfitting. Analysis of feature importances reveals that exclamation density, rating-sentiment discordance, and specific n-grams ('highly recommend', 'five stars', 'waste of money') serve as dominant predictors.

## VI. SYSTEM ARCHITECTURE & PRODUCTION SERVING

ReviewGuard bridges experimental machine learning and enterprise production through an asynchronous microservice architecture:
• API Layer: A high-throughput FastAPI service loads the serialized Scikit-Learn pipeline (models/best_model.pkl) into memory on startup. The POST /predict endpoint executes tokenization, heuristic feature extraction, vectorization, and calibrated inference in under 15 milliseconds per request.
• Client Interface: A responsive React 19 single-page application built on Apple iOS 27 glassmorphic design principles. The interface provides diagnostic sample presets, an interactive 5-star selector, real-time radar scanning animations, and comparative telemetry metrics.
• Edge Deployment: Hosted on Cloudflare Pages global content delivery network with automated CI/CD builds.

## VII. CONCLUSION & FUTURE WORK

This paper presented ReviewGuard, an end-to-end deceptive product review detection system. By marrying sublinear TF-IDF n-grams with behavioral heuristic signals—notably the Rating-Sentiment Discordance metric—our Platt-calibrated Linear SVM achieved a 91.1% F1-score and 0.968 ROC-AUC on 40,432 Amazon reviews, while sustaining sub-15ms inference latency.

Future research will incorporate Graph Neural Networks (GNNs) to detect collusive reviewer cartels and explore cross-lingual transfer learning for multi-region e-commerce deployment.

## REFERENCES

[1] N. Jindal and B. Liu, 'Opinion spam and analysis,' in Proc. 2008 Int. Conf. Web Search Data Mining (WSDM), 2008, pp. 219–230.
[2] M. Ott, Y. Choi, C. Cardie, and J. T. Hancock, 'Finding deceptive opinion spam by any stretch of the imagination,' in Proc. 49th Annu. Meeting Assoc. Comput. Linguistics, 2011, pp. 309–319.
[3] A. Mukherjee, V. Venkataraman, B. Liu, and N. Glance, 'What Yelp fake review filter might be doing?' in Proc. 7th Int. AAAI Conf. Weblogs Social Media (ICWSM), 2013, pp. 409–418.
[4] C. Hutto and E. Gilbert, 'VADER: A parsimonious rule-based model for sentiment analysis of social media text,' in Proc. 8th Int. AAAI Conf. Weblogs Social Media, 2014, pp. 216–225.
[5] J. Platt, 'Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods,' Adv. Large Margin Classif., vol. 10, no. 3, pp. 61–74, 1999.
[6] J. D. M. Rennie, L. Shih, J. Teevan, and D. R. Karger, 'Tackling the poor assumptions of naive Bayes text classifiers,' in Proc. 20th Int. Conf. Mach. Learn. (ICML), 2003, pp. 616–623.
[7] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, 'BERT: Pre-training of deep bidirectional transformers for language understanding,' in Proc. NAACL-HLT, 2019, pp. 4171–4186.
[8] F. Pedregosa et al., 'Scikit-learn: Machine learning in Python,' J. Mach. Learn. Res., vol. 12, pp. 2825–2830, 2011.

