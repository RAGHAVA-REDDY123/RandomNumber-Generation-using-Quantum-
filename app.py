
import streamlit as st
import matplotlib.pyplot as plt
from quantum.qrng import generate_quantum_bits, generate_bell_bits
from quantum.classical_rng import generate_classical_bits
from quantum.analytics import analyze_bits
from quantum.state_utils import get_superposition_state, get_basic_circuit_diagram

st.set_page_config(page_title='Quantum QRNG Dashboard', layout='wide')
st.title('Quantum Random Number Generator Dashboard')

mode = st.sidebar.selectbox('Mode', ['Basic QRNG', 'Bell-State QRNG'])
n = st.sidebar.number_input('Number of bits', min_value=10, max_value=5000, value=100)
noise = st.sidebar.checkbox('Enable Noise Simulation')

if st.button('Generate'):
    bits = generate_quantum_bits(n, noise=noise) if mode == 'Basic QRNG' else generate_bell_bits(n, noise=noise)
    classical = generate_classical_bits(n)
    qa = analyze_bits(bits)
    ca = analyze_bits(classical)

    st.subheader('Generated Quantum Bits')
    st.code(bits[:500] + ('...' if len(bits)>500 else ''))

    c1, c2 = st.columns(2)
    with c1:
        st.metric('Quantum Entropy', f"{qa['entropy']:.4f}")
        st.metric('Quantum P(0)', f"{qa['p0']:.2%}")
        st.metric('Quantum P(1)', f"{qa['p1']:.2%}")
    with c2:
        st.metric('Classical Entropy', f"{ca['entropy']:.4f}")
        st.metric('Classical P(0)', f"{ca['p0']:.2%}")
        st.metric('Classical P(1)', f"{ca['p1']:.2%}")

    fig = plt.figure()
    plt.bar(['0','1'], [qa['zeros'], qa['ones']])
    st.pyplot(fig)

    fig2 = plt.figure()
    plt.bar(['Quantum','Classical'], [qa['entropy'], ca['entropy']])
    st.pyplot(fig2)

st.subheader('Quantum Circuit')
st.text(get_basic_circuit_diagram())

st.subheader('Statevector Before Measurement')
st.code(str(get_superposition_state()))
