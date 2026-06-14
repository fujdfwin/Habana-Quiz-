import streamlit as st
import random

# Configuração da página
st.set_page_config(
    page_title="Habama Quiz", 
    page_icon="https://upload.wikimedia.org/wikipedia/commons/b/bd/Flag_of_Cuba.svg", 
    layout="centered"
)

# Lista de perguntas original
@st.cache_data
def get_questions():
    questions_list = [
        {"question": "¿Cuál es la capital de Cuba?", "options": ["A) La Habana", "B) Santiago", "C) Trinidad"], "answer": "A"},
        {"question": "¿Cuál es el idioma oficial de Cuba?", "options": ["A) Inglés", "B) Español", "C) Portugués"], "answer": "B"},
        {"question": "¿Cuba es una isla?", "options": ["A) Sí", "B) No", "C) Un poco"], "answer": "A"},
        {"question": "¿Cuál es la moneda de Cuba?", "options": ["A) Real", "B) Euro", "C) Peso"], "answer": "C"},
        {"question": "¿Qué playa es famosa en Cuba?", "options": ["A) Varadero", "B) Copacabana", "C) Miami Beach"], "answer": "A"},
        {"question": "¿Qué ciudad tiene muchos carros antigos?", "options": ["A) La Habana", "B) Lima", "C) Bogotá"], "answer": "A"},
        {"question": "¿Qué bebida cubana es famosa?", "options": ["A) Mojito", "B) Café", "C) Té"], "answer": "A"},
        {"question": "¿La Habana Vieja es un lugar histórico?", "options": ["A) Sí", "B) No", "C) Tal vez"], "answer": "A"},
        {"question": "¿Qué música es tradicional en Cuba?", "options": ["A) Rock", "B) Son Cubano", "C) Funk"], "answer": "B"},
        {"question": "¿La salsa es popular en Cuba?", "options": ["A) Sí", "B) No", "C) Poco"], "answer": "A"},
        {"question": "¿Los puros cubanos son famosos?", "options": ["A) Sí", "B) No", "C) Más o menos"], "answer": "A"},
        {"question": "¿Qué instrumento es comum en Cuba?", "options": ["A) Bongó", "B) Piano", "C) Violín"], "answer": "A"},
        {"question": "¿Qué significa 'Hola'?", "options": ["A) Adiós", "B) Saludo", "C) Gracias"], "answer": "B"},
        {"question": "¿Qué significa 'Gracias'?", "options": ["A) Perdón", "B) Agradecimiento", "C) Despedida"], "answer": "B"},
        {"question": "¿Como se dice amigo en español?", "options": ["A) Amigo", "B) Enemy", "C) Brother"], "answer": "A"},
        {"question": "¿Qué significa 'Hasta luego'?", "options": ["A) Buenos días", "B) Hasta pronto", "C) Buenas noches"], "answer": "B"},
        {"question": "¿Cuba tiene clima tropical?", "options": ["A) Sí", "B) No", "C) Frío"], "answer": "A"},
        {"question": "¿Qué es comum ver en La Habana?", "options": ["A) Carros clásicos", "B) Nieve", "C) Castillos medievales"], "answer": "A"},
        {"question": "¿Cuba es famosa por qué produto?", "options": ["A) Chocolate", "B) Puros", "C) Queso"], "answer": "B"},
        {"question": "¿El béisbol es popular en Cuba?", "options": ["A) Sí", "B) No", "C) Poco"], "answer": "A"},
        {"question": "BONUS: ¿Quién fue un líder importante de la Revolución Cubana?", "options": ["A) Fidel Castro", "B) Messi", "C) Picasso"], "answer": "A"}
    ]
    random.shuffle(questions_list)
    return questions_list

# Inicialização das variáveis de estado (Session State)
if "questions" not in st.session_state:
    st.session_state.questions = get_questions()
if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "points" not in st.session_state:
    st.session_state.points = 0
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "feedback" not in st.session_state:
    st.session_state.feedback = None

# Função para processar a resposta sem quebrar o layout
def check_answer(user_choice, correct_answer, is_bonus, options):
    if user_choice is None:
        st.session_state.feedback = ("warning", "⚠️ Por favor, selecciona una opción antes de enviar.")
        return

    user_answer_letter = user_choice[0]
    
    # Primeiro Intento
    if st.session_state.attempts == 0:
        if user_answer_letter == correct_answer:
            points_gained = 20 if is_bonus else 10
            st.session_state.points += points_gained
            st.session_state.current_index += 1
            st.session_state.feedback = ("success", f"🎉 ¡Correcto! +{points_gained} puntos")
        else:
            st.session_state.attempts = 1
            st.session_state.feedback = ("error", "❌ Incorrecto. Tienes una segunda oportunidad.")
            
    # Segundo Intento
    elif st.session_state.attempts == 1:
        if user_answer_letter == correct_answer:
            points_gained = 10 if is_bonus else 5
            st.session_state.points += points_gained
            st.session_state.feedback = ("success", f"👍 ¡Correcto en el segundo intento! +{points_gained} puntos")
        else:
            correct_option = [opt for opt in options if opt.startswith(correct_answer)][0]
            st.session_state.feedback = ("error", f"❌ Incorrecto otra vez. La respuesta correcta era: **{correct_option}**")
        
        st.session_state.attempts = 0
        st.session_state.current_index += 1

# Interface do Usuário
st.title("Habana Quiz")
st.image("https://upload.wikimedia.org/wikipedia/commons/b/bd/Flag_of_Cuba.svg", width=250)
st.subheader("Bienvenido a HabanaQuiz — Juego sobre Cuba y Español")
st.markdown("---")

questions = st.session_state.questions
idx = st.session_state.current_index

# Força o fim do jogo se o índice passar do número de perguntas disponível
if idx >= len(questions):
    st.session_state.game_over = True

# Se o jogo NÃO terminou, mostra a pergunta atual
if not st.session_state.game_over:
    q = questions[idx]
    
    # Barra de Progresso
    progress = idx / len(questions)
    st.progress(progress, text=f"Pregunta {idx + 1} de {len(questions)}")
    
    # Exibir Pontuação Atual na barra lateral
    st.sidebar.metric(label="Puntos Totales", value=st.session_state.points)
    
    # Mostrar a Pergunta
    st.markdown(f"### {q['question']}")
    
    # Seleção de Opção com chave dinâmica para resetar após avançar
    user_choice = st.radio("Selecciona una opción:", q["options"], index=None, key=f"radio_{idx}_{st.session_state.attempts}")
    
    is_bonus = "BONUS" in q["question"]
    
    # Botão de envio simples
    st.button(
        label="Enviar Respuesta", 
        on_click=check_answer, 
        args=(user_choice, q["answer"], is_bonus, q["options"])
    )
    
    # Mostrar o feedback da resposta anterior de forma limpa abaixo do botão
    if st.session_state.feedback:
        tipo, mensagem = st.session_state.feedback
        if tipo == "success":
            st.success(mensagem)
        elif tipo == "error":
            st.error(mensagem)
        elif tipo == "warning":
            st.warning(mensagem)
        # Limpa o feedback para não repetir infinitamente
        st.session_state.feedback = None

else:
    # TELA FINAL DE RESULTADOS
    st.balloons()
    st.markdown("## 🎉 ¡Juego terminado!")
    st.warning(f"🏆 **Tu Puntuación Final es de: {st.session_state.points} puntos**")
    
    pts = st.session_state.points
    if pts >= 180:
        st.success("🥇 **Nivel: Experto** — ¡Eres un verdadeiro conocedor de Cuba!")
    elif pts >= 100:
        st.info("🥈 **Nivel: Muy bueno** — ¡Buen intento, conoces bastante!")
    else:
        st.error("🥉 **Nivel: Sigue pracitcando** — ¡Aprender más sobre Cuba siempre es divertido!")
        
    st.markdown("---")
    
    if st.button("🔄 Jugar de nuevo"):
        st.session_state.clear()
        st.rerun()