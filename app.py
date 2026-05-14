
import streamlit as st
import chess
import requests
import plotly.graph_objects as go

from utils.engine_utils import (
    get_engine_move,
    get_top_moves,
    evaluate_position
)

from analytics.game_analytics import build_game_analysis

st.set_page_config(page_title="Dynamic Multiplayer Chess", layout="wide")

st.title("♟ Dynamic Chess AI + Multiplayer")

if "board" not in st.session_state:
    st.session_state.board = chess.Board()

board = st.session_state.board

mode = st.sidebar.selectbox(
    "Select Mode",
    ["Play vs Computer", "Online Multiplayer"]
)

st.subheader("Current Board")
st.code(str(board))

move_input = st.text_input("Enter Move (UCI)", "e2e4")

if st.button("Play Move"):
    try:
        move = chess.Move.from_uci(move_input)

        if move in board.legal_moves:
            board.push(move)
            st.success(f"Played: {move}")
        else:
            st.error("Illegal Move")
    except:
        st.error("Invalid Move")

if mode == "Play vs Computer":

    if st.button("Computer Move"):
        ai_move = get_engine_move(board)
        board.push(ai_move)
        st.success(f"Computer played: {ai_move}")

st.subheader("Top AI Suggestions")

suggestions = get_top_moves(board)

for idx, move in enumerate(suggestions):
    st.write(f"{idx+1}. {move}")

st.subheader("Position Evaluation")

evaluation = evaluate_position(board)

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=evaluation,
    title={'text': "Engine Evaluation"}
))

st.plotly_chart(fig, use_container_width=True)

st.subheader("Advanced Analytics")

st.dataframe(build_game_analysis(board))

if board.is_checkmate():
    st.error("CHECKMATE")

if board.is_stalemate():
    st.warning("STALEMATE")
