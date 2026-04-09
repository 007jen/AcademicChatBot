import os
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

PDF_DIR = "./"

def extract_text_from_pdfs():
    chunks = []
    pdf_files = [f for f in os.listdir(PDF_DIR) if f.endswith('.pdf')]
    
    for pdf_file in pdf_files:
        try:
            with open(os.path.join(PDF_DIR, pdf_file), 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page_num, page in enumerate(reader.pages):
                    text = page.extract_text()
                    if text:
                        # Clean up formatting
                        text = re.sub(r'\s+', ' ', text).strip()
                        
                        # Chunk the text into smaller blocks (approx 100 words per chunk)
                        words = text.split()
                        chunk_size = 100
                        for i in range(0, len(words), chunk_size):
                            chunk_text = " ".join(words[i:i+chunk_size])
                            if len(chunk_text) > 20: 
                                chunks.append({
                                    "source": pdf_file,
                                    "page": page_num + 1,
                                    "text": chunk_text
                                })
        except Exception as e:
            print(f"Error reading {pdf_file}: {e}")
            
    return chunks

# Pre-build index when module loads to make interactions instant
print("Building PDF Knowledge Base Index behind the scenes...")
knowledge_chunks = extract_text_from_pdfs()

if knowledge_chunks:
    corpus = [chunk['text'] for chunk in knowledge_chunks]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(corpus)
else:
    vectorizer = None
    tfidf_matrix = None

def get_relevant_context(query, top_k=3):
    """Finds the top_k most relevant paragraphs from all PDFs combined."""
    if vectorizer is None or tfidf_matrix is None:
        return "No PDF knowledge base available."
        
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
    
    # Get highest similarity scores
    top_indices = similarities.argsort()[-top_k:][::-1]
    
    context = ""
    for idx in top_indices:
        if similarities[idx] > 0.02: # Only include if it's somewhat related
            chunk = knowledge_chunks[idx]
            context += f"\n[From {chunk['source']}, Page {chunk['page']}]: {chunk['text']}\n"
            
    if not context:
        return "No highly relevant information found in the PDFs for your query."
        
    return context
