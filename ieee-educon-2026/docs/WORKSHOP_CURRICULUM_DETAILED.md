# Detailed Workshop Curriculum Analysis

**Source:** PowerPoint presentations and Jupyter notebooks from AI Society Workshop Series (Semester 2 2024/2025)

---

## Workshop 1: Introduction to AI
**Slides:** 19 | **Format:** In-person & Online

### Learning Objectives
- Understand what AI is and how it works
- Recognize AI applications in everyday life
- Experience training a simple AI model hands-on
- Consider ethical implications of AI technology

### Key Topics Covered

**1. AI in Everyday Life (Starter Activity)**
- Participants identified AI applications they encounter daily
- Discussion of how AI has become ubiquitous in modern technology
- Examples: recommendation systems, voice assistants, image recognition

**2. How AI Works**
- Fundamental concepts of artificial intelligence
- AI upscaling as practical example
- Pattern recognition and learning from data
- Distinction between traditional programming and AI/ML approaches

**3. Basics of Machine Learning**
- Introduction to machine learning concepts
- Training data vs. testing data
- How algorithms learn patterns to make predictions
- Real-world applications across domains

**4. Hands-on Activity: Teachable Machine**
- **Platform:** Google's Teachable Machine (https://teachablemachine.withgoogle.com/)
- **Activity:** Train image classification models in browser
- **Examples:** Dog vs. cat classification using sample images
- **Learning Outcomes:**
  - Immediate feedback on model training
  - Understanding of data requirements
  - Experience with overfitting and underfitting
  - Intuitive grasp of model accuracy

**5. Ethical Considerations in AI**
- Introduction to key ethical issues:
  - Bias and fairness
  - Privacy concerns
  - Transparency and explainability
  - Societal impact

**6. Group Brainstorm**
- Using AI for Everyday Challenges
- Collaborative discussion activity
- Application of concepts learned

### Pedagogical Approach
- Interactive demonstrations
- Hands-on experimentation with accessible tools
- Group discussions to encourage diverse perspectives
- No coding requirements for accessibility

---

## Workshop 2: Building a Machine Learning Pipeline
**Slides:** 45 | **Notebook:** Comprehensive Jupyter notebook | **Format:** In-person & Online

### Learning Objectives
- Understand end-to-end ML pipeline workflow
- Learn data preprocessing techniques
- Implement various ML algorithms
- Practice prompt engineering with generative AI
- Apply NLP basics

### Key Topics Covered

**1. Recap of Machine Learning**
- Definition: Algorithms which learn patterns in data to make predictions
- Reinforcement of Workshop 1 concepts
- Bridge to more technical content

**2. Types of Data (Comprehensive Coverage)**
- **Numerical Data:** Continuous and discrete values
- **Categorical Data:** Nominal and ordinal variables
- **Text Data:** Natural language, documents
- **Image Data:** Pixels, color channels (RGB values demonstrated)
- **Time Series Data:** Temporal sequences
- **Structured vs. Unstructured Data:** Database tables vs. free-form content

**3. Data Preprocessing**
- **Missing Data:**
  - Understanding reasons for missingness
  - Imputation techniques (mean, median, mode)
  - When to remove vs. impute
- **Noisy Data:**
  - Smoothing techniques
  - Outlier detection
- **Extreme Values:**
  - Identifying outliers using boxplots
  - Treatment strategies
- **Dimensionality Issues:**
  - Curse of dimensionality explanation
  - Principal Component Analysis (PCA) introduction
  - Feature selection vs. feature extraction
- **Categorical Data Encoding:**
  - Label encoding
  - One-hot encoding
  - When to use each approach
- **Normalization & Standardization:**
  - Min-Max scaling (0-1 range)
  - Z-score standardization (mean=0, std=1)
  - When each is appropriate

**4. Types of Machine Learning Models**
- **Supervised Learning:**
  - **Regression:** Linear regression for continuous targets
    - Predicting total_bill from tip and size
    - Mean squared error evaluation
    - Visualizing regression planes in 3D
  - **Classification:** Logistic regression for binary outcomes
    - Predicting high vs. low tips
    - Accuracy metrics
    - Decision boundaries
  - **Decision Trees:**
    - Interpretable models
    - Tree-based predictions
- **Unsupervised Learning:**
  - **Clustering:** K-Means algorithm
    - Grouping similar data points
    - Choosing number of clusters
    - Visualizing clusters
- **Reinforcement Learning:**
  - Conceptual introduction
  - Agent-environment interaction
  - Reward-based learning

**5. Complete ML Pipeline Example**
- **Pipeline Components:**
  1. Data loading (using seaborn's tips dataset)
  2. Exploratory data analysis (histograms, pairplots, correlation matrices)
  3. Data cleaning and preprocessing (imputation, encoding, scaling)
  4. Feature engineering
  5. Model training (using scikit-learn Pipeline)
  6. Model evaluation (accuracy, confusion matrix)
  7. Prediction
- **sklearn Pipeline Integration:**
  - ColumnTransformer for mixed data types
  - SimpleImputer for missing values
  - StandardScaler for normalization
  - OneHotEncoder for categorical variables
  - End-to-end automated workflow

**6. Model Evaluation Metrics**
- Confusion Matrix visualization and interpretation
  - True Positives, True Negatives
  - False Positives (Type I error), False Negatives (Type II error)
- Classification Report (precision, recall, F1-score)
- Heatmap visualization using seaborn

**7. Natural Language Processing (NLP) Basics**
- **Tokenization:**
  - Word-level tokenization using NLTK
  - Sentence splitting
- **Word Embeddings:**
  - Word2Vec model training on sample corpus
  - Vector representations of words
  - Semantic similarity computation
  - t-SNE dimensionality reduction for visualization
  - Word analogies and relationships
- **Brown Corpus Experiments:**
  - Training on larger datasets
  - Parameter tuning (vector_size, window, min_count)
  - Vocabulary size considerations

**8. Prompt Engineering**
- Using generative AI (ChatGPT, etc.) to assist coding
- Writing effective prompts for code generation
- Specifying requirements clearly
- Example prompt structures for ML tasks
- Iterative refinement of AI-generated code

### Hands-on Coding (Jupyter Notebook)
- **Python Basics:** Variables, data types, lists, dictionaries, loops
- **Libraries:** numpy, pandas, matplotlib, seaborn, scikit-learn, gensim
- **Datasets:** Tips dataset (restaurant tipping), Iris dataset, Brown corpus
- **Visualizations:** Histograms, scatter plots, heatmaps, 3D plots, t-SNE embeddings
- **Complete Runnable Examples:** All code cells executable in Google Colab

### Pedagogical Approach
- Progressive complexity: basics → preprocessing → modeling → pipelines
- Hands-on coding with immediate visual feedback
- Real datasets for practical relevance
- Encouraging experimentation and parameter tuning
- Integration of generative AI as learning tool

---

## Workshop 3: Neural Networks
**Slides:** 29 | **Notebook:** Comprehensive Jupyter notebook | **Format:** In-person & Online

### Learning Objectives
- Understand biological inspiration for neural networks
- Learn perceptron and multilayer perceptron architectures
- Grasp forward and backward propagation
- Implement neural networks using Keras/TensorFlow
- Apply CNNs to image classification

### Key Topics Covered

**1. Biological Inspiration**
- **The Human Brain:**
  - ~86 billion neurons
  - Parallel processing architecture
  - Learning through synaptic strengthening
- **Biological Neurons:**
  - Dendrites (inputs)
  - Soma (processing)
  - Axon (output)
  - Synapses (connections)
  - Analogy to artificial neurons

**2. Perceptron**
- The most basic neural network
- Single neuron model
- Weighted inputs and bias
- Linear combination of features
- Binary step activation function

**3. Forward Propagation**
- Input layer → Hidden layers → Output layer
- Weight matrices and bias vectors
- Activation function application
- Computing predictions

**4. Multilayer Perceptron (MLP)**
- Combining multiple perceptrons together
- Hidden layers for complex patterns
- Universal approximation theorem (conceptual)
- Non-linear decision boundaries

**5. Activation Functions**
- **Sigmoid:** Outputs between 0 and 1, gradient vanishing issues
- **ReLU (Rectified Linear Unit):** Max(0, x), most common in hidden layers
- **Tanh:** Outputs between -1 and 1, centered around zero
- **Softmax:** Multi-class classification output layer
- Why non-linearity is essential

**6. Backward Propagation**
- Computing gradients of loss with respect to weights
- Chain rule application
- Error propagation from output to input
- Weight updates based on gradients

**7. Gradient Descent**
- Optimization algorithm for finding minimum loss
- **Visualizing Gradient Descent:** Ball rolling down hill analogy
- **Types:**
  - **Batch Gradient Descent:** All training data at once
  - **Stochastic Gradient Descent (SGD):** One sample at a time
  - **Mini-batch Gradient Descent:** Small batches (most common)
- **Local vs. Global Minimums:** Challenge of finding global optimum
- **Learning Rate:**
  - Too high: Oscillation, divergence
  - Too low: Slow convergence
  - Adaptive learning rates (Adam, RMSprop mentioned)

**8. Loss Functions**
- **Mean Squared Error (MSE):** Regression tasks
- **Binary Cross-Entropy:** Binary classification
- **Categorical Cross-Entropy:** Multi-class classification
- Matching loss function to task

**9. Building a Neural Network**
- **Keras/TensorFlow Framework:**
  - Sequential API for simple architectures
  - Functional API for complex graphs
  - Model compilation (optimizer, loss, metrics)
  - Model training (fit method)
  - Model evaluation and prediction

**10. Common Problems**
- **Overfitting:**
  - Model memorizes training data
  - Poor generalization to test data
  - Solutions: Dropout, regularization, more data
- **Underfitting:**
  - Model too simple for data complexity
  - Solutions: More layers, more neurons, more training
- **Vanishing/Exploding Gradients:**
  - Deep networks struggle with gradient flow
  - Solutions: ReLU activation, batch normalization, skip connections

**11. Convolutional Neural Networks (CNNs)**
- **Image Data Handling:**
  - 2D spatial structure (height × width × channels)
  - Color channel representation (RGB)
  - Pixel value normalization
- **Convolutional Layers:**
  - Local receptive fields
  - Shared weights (filters/kernels)
  - Feature map generation
  - Hierarchical feature learning
- **Pooling Layers:**
  - Dimensionality reduction
  - Max pooling, average pooling
  - Translation invariance
- **CNN Architecture:**
  - Convolution → Activation → Pooling (repeated)
  - Flattening
  - Fully connected layers for classification

**12. Simulating the Brain?**
- Discussion: Are neural networks truly brain-like?
- Differences between biological and artificial neurons
- Simplifications and abstractions
- Current limitations and future directions

### Hands-on Coding (Jupyter Notebook)

**1. Introduction to Neural Networks**
- **Iris Dataset Classification:**
  - 4 features (sepal/petal length/width)
  - 3 species classes
  - Simple MLP with 2 hidden layers
  - Training loop with epochs
  - Plotting training/validation accuracy curves
- **Gradient Descent Visualization:**
  - Demonstrating convergence
  - Effect of learning rate
- **Child-Like Summary Section:**
  - Simplifying concepts for deeper understanding
  - Analogies and metaphors

**2. MNIST Digit Classification**
- **Dataset:**
  - 70,000 handwritten digits (0-9)
  - 28×28 grayscale images
  - Standard benchmark for image classification
- **Preprocessing:**
  - Reshaping images to vectors (784 dimensions)
  - Pixel normalization (0-255 → 0-1)
  - One-hot encoding labels
- **Model Architecture:**
  - Input layer (784 neurons)
  - Hidden layers with ReLU activation
  - Dropout for regularization
  - Output layer (10 neurons, softmax)
- **Training:**
  - Batch gradient descent
  - Validation split for monitoring
  - Early stopping concepts
- **Evaluation:**
  - Test accuracy
  - Confusion matrix
  - Misclassification analysis
- **Visualization:**
  - Displaying sample images
  - Plotting training curves
  - Showing predictions vs. actuals

**3. Using Generative AI for Experiments**
- Prompting for neural network code
- Asking for architecture suggestions
- Debugging with AI assistance
- Learning hyperparameter tuning strategies

### Pedagogical Approach
- Building from biological analogy to mathematical model
- Visual explanations of abstract concepts
- Progressive complexity (perceptron → MLP → CNN)
- Hands-on implementation with popular frameworks
- Real-world benchmark dataset (MNIST)
- Encouraging experimentation with hyperparameters

---

## Workshop 4: Ethics of AI
**Slides:** 40 | **Format:** In-person & Online

### Learning Objectives
By the end of this workshop, participants should be more aware of:
- Job displacement concerns
- Bias and discrimination in AI systems
- Privacy and trust issues
- Black-box nature of complex models
- Over-reliance and autonomy questions
- Accessibility challenges
- Responsibility and accountability
- Environmental impact
- Security vulnerabilities
- Intellectual property concerns
- Political implications
- Surveillance and misinformation

### Key Topics Covered

**1. Ice Breaker (5 mins)**
- Discussion: "What's one ethical dilemma you've heard about in tech recently?"
- Group engagement and perspective sharing
- Setting collaborative tone

**2. Job Displacement**
- Automation replacing human workers
- Which jobs are most at risk?
- Economic inequality implications
- Need for reskilling and adaptation
- Universal basic income discussions
- Historical parallels to Industrial Revolution

**3. Bias & Discrimination (5 mins discussion)**
- **Types of Bias:**
  - Training data bias
  - Algorithmic bias
  - Deployment bias
- **Real-World Examples:**
  - Hiring algorithms discriminating by gender/race
  - Facial recognition accuracy disparities
  - Loan approval bias
  - Criminal justice risk assessment tools
- **Discussion Activity:** How can we detect and mitigate bias?
- **Solutions:**
  - Diverse training data
  - Fairness metrics
  - Regular auditing
  - Diverse development teams

**4. Privacy & Trust**
- Data collection extent and scope
- Who owns personal data?
- Data breaches and security
- Consent and transparency
- Right to be forgotten (GDPR)
- Trade-off between personalization and privacy

**5. Black-Box Nature (5 mins discussion)**
- **Discussion:** "What's the problem with models of a black-box nature?"
- Interpretability vs. accuracy trade-off
- Need for explainable AI in critical domains
- Medical diagnosis, loan decisions, criminal justice
- Stakeholder right to explanation
- Techniques: LIME, SHAP, attention mechanisms

**6. Over-Reliance & Autonomy**
- Humans deferring too much to AI decisions
- Loss of critical thinking skills
- Automation complacency
- Human-in-the-loop importance
- When should humans override AI?
- **Activity: "Your turn."** - Case study discussion

**7. Accessibility**
- Digital divide: Who has access to AI technologies?
- Economic barriers to AI education and tools
- Geographic disparities (developed vs. developing nations)
- Language and cultural accessibility
- Disability accommodations in AI interfaces
- Making AI democratically available

**8. Responsibility & Accountability**
- Who is responsible when AI makes mistakes?
  - Developers?
  - Companies deploying AI?
  - Users?
  - The AI itself?
- Legal frameworks lagging behind technology
- Product liability for AI systems
- Insurance and risk management
- Need for regulatory frameworks

**9. Environmental Impact (5 mins discussion)**
- **Energy Consumption:**
  - Training large models (e.g., GPT-3) carbon footprint
  - Data center electricity usage
  - Cooling requirements
- **Discussion:** "When do we stop?" - Trade-off between model performance and environmental cost
- E-waste from hardware requirements
- Sustainable AI development practices
- Green computing initiatives

**10. Security & Hacking**
- Adversarial attacks on AI models
- Data poisoning
- Model inversion attacks (extracting training data)
- Deepfakes and synthetic media
- AI-powered cyber attacks
- Defensive measures and robustness testing

**11. Medical Diagnosis**
- AI as diagnostic aid vs. replacement for doctors
- Liability when AI misdiagnoses
- Patient trust and consent
- Regulatory approval processes
- Integration with clinical workflows
- Benefits: Early detection, pattern recognition in imaging

**12. Intellectual Property (IP) (5 mins discussion)**
- **Discussion:** "What are your thoughts?"
- Who owns AI-generated content?
  - Art, music, writing created by AI
  - Inventions discovered by AI
- Training data copyright issues
- Fair use debates
- Plagiarism and originality
- Legal precedents being set

**13. Politics**
- AI influence on elections and public opinion
- Algorithmic news curation and filter bubbles
- Microtargeting and manipulation
- Deepfakes of political figures
- Social media moderation challenges
- **Spending:** ~£180B mentioned (likely referring to government/corporate AI investment)
- Geopolitical AI race (US, China, EU)
- AI in military and defense applications
- Regulation debates (US vs. EU approaches)
- Power concentration in tech companies

**14. Surveillance (5 mins discussion)**
- Facial recognition in public spaces
- Mass surveillance capabilities
- Authoritarian use of AI for social control
- Balance between security and civil liberties
- Tracking and profiling individuals
- Corporate surveillance (user behavior tracking)
- Privacy erosion

**15. Misinformation**
- AI-generated fake news
- Deepfakes (video, audio, images)
- Automated bot networks spreading disinformation
- Impact on democracy and public discourse
- Detection challenges
- Platform responsibility
- Media literacy importance

**16. Plenary Discussion**
- Synthesizing learning across topics
- Identifying interconnections between ethical issues
- Personal commitments to ethical AI use
- What can individuals do?

### Pedagogical Approach
- **Highly Interactive:** Frequent 5-minute discussions throughout
- **Discussion-Based Learning:** Encouraging critical thinking and debate
- **Real-World Examples:** Grounding abstract ethics in concrete cases
- **Provocative Questions:** Stimulating deep reflection
- **Diverse Perspectives:** Leveraging interdisciplinary audience backgrounds
- **No "Right Answers":** Exploring complexity and trade-offs
- **Empowering Students:** Making ethics personal and actionable

### Most Thought-Provoking Session
According to workshop description: "You might think this is boring and want to skip this one out, but it will be the most insightful and thought-provoking session."

Feedback confirmed: Participants particularly valued the ethics discussions and appreciated the interdisciplinary composition that facilitated rich conversations.

---

## Workshop 5: AI Mini-Hackathon
**Slides:** 12 | **Format:** In-person & Online

### Learning Objectives
- Apply learning from Workshops 1-4 in integrated project
- Work collaboratively in teams
- Navigate complete ML workflow independently
- Develop presentation skills
- Consolidate conceptual and practical knowledge

### Structure

**Starter Activity**
- Open necessary websites:
  - github.com/omariosc/ai-workshops (workshop materials)
  - colab.google.com (coding environment)
- Form teams
- Choose problem domain

### Hackathon Steps

**📂 Step 1: Find a Dataset**
- Explore dataset repositories:
  - Kaggle
  - UCI Machine Learning Repository
  - Data.gov
  - Google Dataset Search
- Choose dataset relevant to team interests
- Consider:
  - Dataset size and cleanliness
  - Problem complexity
  - Domain interest
  - Feasibility within time constraints

**🔎 Step 2: Explore & Clean the Data**
- Load dataset into Colab notebook
- Exploratory data analysis (EDA):
  - Summary statistics
  - Distributions
  - Missing values analysis
  - Correlations
- Data cleaning:
  - Handle missing values
  - Remove outliers
  - Feature engineering
  - Encoding categorical variables

**🧠 Step 3: Use AI to Uncover Insights**
- Apply unsupervised learning:
  - Clustering for pattern discovery
  - PCA for dimensionality reduction
- Identify interesting patterns
- Formulate hypotheses
- Use generative AI to assist analysis

**🤖 Step 4: Build AI Models**
- **Resources Provided:**
  - Microsoft Azure ML Algorithm Cheat Sheet (https://learn.microsoft.com/en-us/azure/machine-learning/algorithm-cheat-sheet)
  - Scikit-learn algorithm selection flowchart
- **Model Selection:**
  - Match algorithm to problem type
  - Consider interpretability vs. accuracy
  - Try multiple approaches
- **Model Training:**
  - Split data appropriately
  - Set up pipelines
  - Train models
  - Tune hyperparameters
- **Model Evaluation:**
  - Use appropriate metrics
  - Cross-validation
  - Compare models

**📊 Step 5: Visualize & Present Insights**
- Create compelling visualizations:
  - Charts and graphs
  - Confusion matrices
  - Feature importance plots
- Tell a data story
- Prepare presentation:
  - Problem statement
  - Approach
  - Results
  - Insights and recommendations
- Practice for Showcase (Workshop 6)

### 🏆 Judging Criteria (Introduced)
- Criteria presented to guide work
- Sets expectations for Workshop 6 showcase
- Likely includes:
  - Technical implementation quality
  - Creativity and innovation
  - Presentation clarity
  - Insights derived
  - Teamwork

### Pedagogical Approach
- **Self-Directed Learning:** Minimal scaffolding, maximum autonomy
- **Collaborative Problem-Solving:** Team-based work
- **Open-Ended Challenge:** No prescribed solution
- **Consolidation:** Bringing together all previous workshop concepts
- **Authentic Task:** Real datasets, real problems
- **Scaffolding Removed:** From guided tutorials to independent application

---

## Workshop 6: AI Project Showcase
**Slides:** 3 | **Format:** Hybrid (Simultaneous In-Person & Online)

### Structure

**Purpose:**
- Provide platform for teams to present hackathon projects
- Celebrate learning journey
- Foster community and peer learning
- Recognize achievements

**🏆 Judging Criteria**
- Detailed rubric for evaluating presentations
- Likely dimensions:
  - Problem selection and relevance
  - Data handling and preprocessing quality
  - Model selection appropriateness
  - Technical execution
  - Insight quality and novelty
  - Presentation clarity and engagement
  - Creativity and innovation
  - Teamwork demonstration

**Format:**
- Team presentations (likely 5-10 minutes each)
- Q&A sessions
- Peer feedback
- Potential prizes or recognition
- Hybrid delivery allowing remote participants to present and attend

**Contact & Next Steps:**
- Workshop materials: github.com/omariosc/aisoc-workshops
- Email: O.Choudhry@leeds.ac.uk
- Invitation to continued engagement with AI Society
- Advanced talks and future workshops advertised

### Pedagogical Significance
- **Metacognitive Reflection:** Presenting forces consolidation of learning
- **Public Speaking Practice:** Valuable transferable skill
- **Community Building:** Strengthening AI Society network
- **Motivation:** Recognition and celebration sustain long-term engagement
- **Peer Learning:** Exposure to diverse approaches and domains

---

## Cross-Cutting Pedagogical Themes

### 1. Progressive Complexity
- Workshop 1: Conceptual introduction, no coding
- Workshop 2: Coding fundamentals, guided examples
- Workshop 3: More advanced algorithms, deeper theory
- Workshop 4: Critical thinking and ethics (non-technical)
- Workshop 5: Independent application
- Workshop 6: Presentation and reflection

### 2. Accessibility for Non-Specialists
- Simple language and analogies throughout
- Visual explanations prioritized
- No assumed prior knowledge
- Multiple entry points (online materials, recordings)
- Avoiding jargon or defining when necessary
- Theoretical understanding emphasized over tool mastery

### 3. Hands-On, Interactive Learning
- Workshop 1: Teachable Machine
- Workshop 2: Jupyter notebooks with immediate feedback
- Workshop 3: MNIST classification
- Workshop 4: Discussion activities
- Workshop 5: Hackathon project
- Workshop 6: Presentations

### 4. Ethical Integration
- Workshop 1: Ethical considerations introduced early
- Workshop 4: Dedicated deep dive into ethics
- Throughout: Responsibility, bias, fairness emphasized
- Interdisciplinary perspectives valued

### 5. Generative AI as Learning Tool
- Workshop 2 & 3: Prompt engineering taught explicitly
- Encouraging use of ChatGPT, etc. for code assistance
- Modern, realistic approach to learning programming
- Metacognitive skill: Asking good questions

### 6. Community and Networking
- AI Society hub model
- Diverse disciplines encouraged
- Collaborative activities throughout
- Continued engagement beyond workshops (consultations, advanced talks)
- GitHub repository for asynchronous learning

### 7. Open Educational Resources
- All materials on GitHub (github.com/omariosc/aisoc-workshops)
- Reusable and adaptable
- Promoting global access
- Jupyter notebooks runnable on free platforms (Google Colab)

---

## Curriculum Alignment with Learning Sciences Best Practices

### Constructivism
- Building on prior knowledge (recaps in each workshop)
- Active knowledge construction through hands-on projects
- Social learning through discussions and teamwork

### Scaffolding
- Gradual removal of support (Workshop 1 → Workshop 5)
- Worked examples before independent practice
- Resources provided then autonomy increased

### Authenticity
- Real datasets (tips, Iris, MNIST, Brown corpus)
- Real-world problems in hackathon
- Genuine applications across disciplines

### Metacognition
- Reflection activities (plenaries)
- Explaining code through comments
- Teaching use of AI as thinking partner

### Inclusive Excellence
- Multiple formats (in-person, online, hybrid)
- Varied activities (individual, group, discussion)
- No financial barriers
- Welcoming non-specialists explicitly

---

**Total Workshop Hours:** ~12 hours of instruction + hackathon time
**Total Slides:** 148 slides
**Notebooks:** 2 comprehensive Jupyter notebooks with ~70+ code cells
**Datasets:** Tips, Iris, MNIST, Brown corpus, student-selected (Workshop 5)
**Coding Languages/Tools:** Python, Jupyter, Google Colab, Teachable Machine
**Libraries:** numpy, pandas, matplotlib, seaborn, scikit-learn, Keras/TensorFlow, gensim, NLTK

---

## Assessment of Curriculum Quality

### Strengths
1. **Comprehensive Coverage:** From basics to neural networks in 5 sessions
2. **Practical Application:** Hands-on throughout, culminating in hackathon
3. **Ethical Grounding:** Dedicated workshop on ethics, integrated throughout
4. **Accessibility:** Thoughtfully designed for non-technical audiences
5. **Modern Pedagogy:** Generative AI integration, active learning, collaboration
6. **Open Resources:** GitHub materials promote reproducibility and scaling
7. **Progressive Structure:** Logical skill building across workshops
8. **Interdisciplinary Orientation:** Valued diverse perspectives, domain applications

### Considerations for Future Iterations
1. **Differentiated Tracks:** Some wanted more coding, others less (as noted in feedback)
2. **Session Length:** 1-hour feedback indicated too short; consider 90-120 minutes
3. **Prerequisite Guidance:** Self-assessment tool for participants to choose appropriate level
4. **Advanced Follow-Up:** Series for those completing foundational workshops
5. **Domain-Specific Modules:** AI in Healthcare, AI in Law, etc. for deeper application
6. **Assessment:** Formalize pre-post knowledge checks for learning outcome measurement
7. **Longer Hackathon:** Half-day or full-day for more ambitious projects
8. **Tighter Workshop 6 Timing:** Reduce gap (Feb → April) to maintain momentum

---

**Document Created:** November 15, 2025
**Source Materials:** PowerPoint files and Jupyter notebooks from /Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/Documents/Portfolio/Work Experience/AI Society/Workshops/2024 2025 Semester 2/
