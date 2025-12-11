import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Intelligence Hub Platform",
    page_icon="🔐",
)


def initialize_session_variables():
    """Initialize session state variables if they don't exist"""
    default_values = {
        "logged_in": False,
        "username": None,
        "role": None
    }

    for key, value in default_values.items():
        if key not in st.session_state:
            st.session_state[key] = value


def display_welcome_screen():
    """Show the main welcome interface for authenticated users"""
    st.title("Intelligence Hub Platform")
    st.success(f"Welcome, {st.session_state.username} | Role: {st.session_state.role}")
    st.write("Navigate through the sidebar to access domain-specific dashboards.")


def check_authentication():
    """Verify user authentication status and redirect if needed"""
    if not st.session_state.logged_in:
        st.switch_page("Pages/Login.py")
        return False
    return True


# Main execution flow
def main():
    initialize_session_variables()

    if check_authentication():
        display_welcome_screen()


if __name__ == "__main__":
    main()