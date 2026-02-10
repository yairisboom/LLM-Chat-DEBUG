"""Streamlit CSV Table Editor with AI response generation.

Main UI for the LLM Chat DEBUG project.
"""

import streamlit as st
import pandas as pd
from data_layer import load_csv, ensure_schema, validate, save_csv, get_editable_columns, add_row, remove_row
from ai_sync import call_llm_stub, log_call


st.set_page_config(page_title="LLM CSV Editor", layout="wide")
st.title("LLM Chat DEBUG - CSV Table Editor")

# Initialize session state
if "df" not in st.session_state:
	try:
		st.session_state.df = load_csv("data.csv")
		st.session_state.df = ensure_schema(st.session_state.df)
	except FileNotFoundError:
		st.session_state.df = pd.DataFrame()

if "errors" not in st.session_state:
	st.session_state.errors = []

if "current_file" not in st.session_state:
	st.session_state.current_file = "data.csv"

df = st.session_state.df

# --- File Management Section ---
st.sidebar.header("📂 File Management")
st.sidebar.write(f"**Current file:** {st.session_state.current_file}")

# Upload file option
uploaded_file = st.sidebar.file_uploader("Load a different CSV file:", type=["csv"])
if uploaded_file is not None:
	try:
		st.session_state.df = pd.read_csv(uploaded_file)
		st.session_state.df = ensure_schema(st.session_state.df)
		st.session_state.current_file = uploaded_file.name
		df = st.session_state.df
		st.sidebar.success(f"✓ Loaded: {uploaded_file.name}")
	except Exception as e:
		st.sidebar.error(f"Error loading file: {e}")

# Reset to default button
if st.sidebar.button("🔄 Reset to data.csv"):
	try:
		st.session_state.df = load_csv("data.csv")
		st.session_state.df = ensure_schema(st.session_state.df)
		st.session_state.current_file = "data.csv"
		df = st.session_state.df
		st.sidebar.success("✓ Reset to data.csv")
	except FileNotFoundError:
		st.sidebar.error("data.csv not found!")
	st.rerun()






# --- Display Current Data ---
st.header("Data Table")

if not df.empty:
	# Display as editable table via columns
	st.write("### Edit Data Below")
    
	# Create two columns for display and editing
	col1, col2 = st.columns([3, 1])
    
	with col1:
		# Display table (read-only view first)
		st.dataframe(df, use_container_width=True)
    
	with col2:
		st.write("**Actions**")
		if st.button("➕ Add Row", key="add_row_btn"):
			st.session_state.df = add_row(st.session_state.df)
			df = st.session_state.df
			st.success("✓ New row added!")
			st.rerun()
    
	# --- Edit Section ---
	with st.expander("✏️ Edit Row", expanded=True):
		if len(df) > 0:
			row_idx = st.selectbox("Select row to edit:", range(len(df)), key="edit_row_select")
			
			st.write(f"**Editing Row {row_idx}**")
			
			# Create input fields for editable columns
			edited_row = df.iloc[row_idx].copy()
			editable_cols = get_editable_columns(df)
			
			# Display Index and AI Answer (read-only)
			col_ro1, col_ro2 = st.columns(2)
			with col_ro1:
				st.text_input("Index (read-only):", value=str(edited_row.get("index", "")), disabled=True, key=f"ro_index_{row_idx}")
			with col_ro2:
				st.text_area("AI Answer (read-only):", value=str(edited_row.get("ai_answer", "")), disabled=True, height=80, key=f"ro_ai_answer_{row_idx}")
			
			# Editable fields
			for col in editable_cols:
				new_val = st.text_input(
					f"{col}:", 
					value=str(edited_row.get(col, "")),
					key=f"edit_{col}_{row_idx}"
				)
				edited_row[col] = new_val
			
			# Update and Delete buttons
			update_col, delete_col = st.columns(2)
			with update_col:
				if st.button("✓ Update Row", key=f"update_btn_{row_idx}"):
					st.session_state.df.iloc[row_idx] = edited_row
					st.success(f"Row {row_idx} updated!")
					st.rerun()
			
			with delete_col:
				if st.button("🗑️ Delete Row", key=f"delete_btn_{row_idx}"):
					st.session_state.df = remove_row(st.session_state.df, row_idx)
					st.success(f"Row deleted! All indices updated.")
					st.rerun()
	
	# --- Generate AI Response ---
	with st.expander("🤖 Generate AI Response"):
		if len(df) > 0:
			gen_row_idx = st.selectbox("Select row for generation:", range(len(df)), key="gen_row_select")
			
			if st.button("🤖 Generate AI Answer"):
				row_data = st.session_state.df.iloc[gen_row_idx].to_dict()
				response = call_llm_stub(row_data)

				# Update ai_answer in the DataFrame
				st.session_state.df.at[gen_row_idx, "ai_answer"] = response

				# Log the call (generate action)
				log_call(row_data, response, "logs.csv", action="generate")

				st.success("✓ AI response generated!")

				# Display response in a nice expandable section and show related log
				with st.expander("📝 Generated Response (click to expand)", expanded=True):
					st.markdown(response)
					# Show the related logs for this index as a vertical list and last timestamp
					try:
						logs_df = pd.read_csv("logs.csv")
						idx_val = row_data.get("index")
						matching = logs_df[logs_df["index"] == idx_val]
						if not matching.empty:
							# show each entry as a small block
							for _, r in matching.iterrows():
								st.markdown(f"- **Model:** {r.get('model','')}  \n  **Temperature:** {r.get('temperature','')}  \n  **System Prompt:** {r.get('system_prompt','')}  \n  **User Prompt:** {r.get('user_prompt','')}  \n  **Response:** {r.get('response','')}  \n  **Generated at:** {r.get('timestamp','')}" )
							# highlight last timestamp
							last_ts = matching['timestamp'].iloc[-1]
							st.write(f"\n**Last generated at:** {last_ts}")
						else:
							st.info("No logs found for this row yet.")
					except FileNotFoundError:
						st.info("No logs file found.")
					except Exception as e:
						st.error(f"Error reading logs: {e}")

				st.rerun()
	
	# --- Display Errors (if any) ---
	if st.session_state.errors:
		with st.expander("⚠️ Validation Errors"):
			for err in st.session_state.errors:
				st.write(f"  • {err}")

	# --- Logs View ---
	with st.expander("📋 AI Call Logs"):
		try:
			logs_df = pd.read_csv("logs.csv")
			if not logs_df.empty:
				# show last 10 entries
				st.write(f"Showing last {min(10, len(logs_df))} log entries")
				st.dataframe(logs_df.tail(10))
				with open("logs.csv", "rb") as logs_file:
					st.download_button("⬇️ Download logs.csv", data=logs_file, file_name="logs.csv")
				# Add quick per-row log viewer: choose index to inspect
				idxs = logs_df["index"].unique().tolist()
				selected_idx = st.selectbox("Inspect logs for index:", options=["(none)"] + idxs, key="log_index_select")
				if selected_idx and selected_idx != "(none)":
					selected_logs = logs_df[logs_df["index"] == selected_idx]
					st.write(f"Showing {len(selected_logs)} log(s) for {selected_idx}")
					st.dataframe(selected_logs)
			else:
				st.info("No logs recorded yet.")
		except FileNotFoundError:
			st.info("No logs file found.")
		except Exception as e:
			st.error(f"Error reading logs: {e}")
	
	# --- Validation & Save (at the end) ---
	st.divider()
	with st.expander("💾 Save & Validate", expanded=False):
		col_validate, col_save = st.columns(2)
		
		with col_validate:
			if st.button("🔍 Validate Data"):
				st.session_state.errors = validate(st.session_state.df)
				if st.session_state.errors:
					st.error(f"Found {len(st.session_state.errors)} validation error(s):")
					for err in st.session_state.errors:
						st.write(f"  • {err}")
				else:
					st.success("✓ All data is valid!")
		
		with col_save:
			if st.button("💾 Save CSV"):
				errors = validate(st.session_state.df)
				if errors:
					st.error("Cannot save: validation errors exist. Fix them first.")
					for err in errors:
						st.write(f"  • {err}")
				else:
					save_csv(st.session_state.df, "data.csv")
					# Log the save action (optional)
					try:
						log_call({"index": "", "model": "", "temperature": "", "system_prompt": "", "user_prompt": ""}, "saved data.csv", "logs.csv", action="save")
					except Exception:
						pass
					st.success("✓ CSV saved successfully!")
    
else:
	st.info("No data loaded. Upload or create a CSV file.")
	if st.button("📝 Create Sample Data"):
		sample_data = pd.DataFrame({
			"index": ["llm_001", "llm_002"],
			"model": ["gpt-4", "claude-3"],
			"temperature": [0.7, 0.5],
			"context_window": [8000, 100000],
			"system_prompt": ["You are a helpful assistant", "You are an AI assistant"],
			"user_prompt": ["Hello", "What is AI?"],
			"tools": ["web_search", "code_execution"],
			"ai_answer": ["", ""],
		})
		sample_data = ensure_schema(sample_data)
		save_csv(sample_data, "data.csv")
		st.session_state.df = sample_data
		st.success("✓ Sample data created!")
		st.rerun()
