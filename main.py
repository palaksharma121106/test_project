import streamlit as st
st.title("Hello, Streamlit!!!")

from tensorflow.keras.models import load_model
model =load_model('rnn1.keras')

new_review=st.text_area("Enter your review here...")
# from tensorflow.keras.preprocessing.text import Tokenizer
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# tk=Tokenizer()
# tk.fit_on_texts(new_review)
# seq=tk.texts_to_sequences(new_review)
# pad=pad_sequences(seq,maxlen=50,padding="post")
# model.predict(pad)