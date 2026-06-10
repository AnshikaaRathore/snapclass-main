import streamlit as st


from supabase import create_client, Client

supabase: Client = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"]
)

import streamlit as st
print("URL:", st.secrets["SUPABASE_URL"])