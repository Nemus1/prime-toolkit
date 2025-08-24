import streamlit as st
import math

# --- Prime Check Function ---
def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

# --- Semiprime Factorizer ---
def factor_semiprime(n):
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0 and is_prime(i) and is_prime(n // i):
            return (i, n // i)
    return None

# --- Prime List Generator ---
def generate_primes(limit):
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes

# --- Streamlit UI ---
st.title("🔢 Prime & Semiprime Toolkit")

tab1, tab2, tab3, tab4 = st.tabs(["Prime Validator", "Semiprime Factorizer", "Prime List Generator", "Prime Education Hub"])

# --- Tab 1: Prime Validator ---
with tab1:
    st.header("🔍 Prime Validator")
    prime_input = st.text_input("Enter a number to check:", placeholder="e.g. 997")
    if st.button("Check Primality"):
        try:
            num = int(prime_input)
            if num < 2:
                st.error("Numbers less than 2 are not prime.")
            elif is_prime(num):
                st.success(f"{num} is a prime number ✅")
            else:
                for i in range(2, int(math.sqrt(num)) + 1):
                    if num % i == 0:
                        st.warning(f"{num} is not prime. Smallest factor: {i}")
                        break
        except ValueError:
            st.error("Please enter a valid integer.")

# --- Tab 2: Semiprime Factorizer ---
with tab2:
    st.header("🧮 Semiprime Factorizer")
    semi_input = st.text_input("Enter a semiprime number:", placeholder="e.g. 221")
    if st.button("Factor Semiprime"):
        try:
            num = int(semi_input)
            result = factor_semiprime(num)
            if result:
                st.success(f"{num} = {result[0]} × {result[1]}")
            else:
                st.warning("Not a valid semiprime or unable to factor.")
        except ValueError:
            st.error("Please enter a valid integer.")

# --- Tab 3: Prime List Generator ---
with tab3:
    st.header("📜 Prime List Generator")
    limit = st.number_input("Generate primes up to:", min_value=2, max_value=100000, value=100)
    if st.button("Generate Primes"):
        primes = generate_primes(limit)
        st.success(f"Found {len(primes)} primes up to {limit}")
        st.code(", ".join(map(str, primes)))

# --- Tab 4: Prime Education Hub ---
with tab4:
    st.header("🎓 Prime Education Hub")
    st.markdown("""
    - **What is a prime number?**  
      A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.

    - **Why are primes important?**  
      Primes are the building blocks of all integers. They're essential in cryptography, computer science, and pure mathematics.

    - **Fun Facts:**  
      - 2 is the only even prime.  
      - There are infinitely many primes (proved by Euclid).  
      - The largest known prime has millions of digits!

    - **Tips for spotting primes:**  
      - If it's even and >2 → not prime  
      - If it ends in 5 and >5 → not prime  
      - Use divisibility rules to eliminate candidates quickly

    - **Advanced Concepts:**  
      - Fermat’s Little Theorem  
      - Sieve of Eratosthenes  
      - Probabilistic primality tests (Miller-Rabin)
    """)

---

This layout makes your app feel like a full-featured number theory lab 🧪. Want to add charts, animations, or even a quiz next? I’m game if you are.