"""Widget request handler (B test repo)."""

def handle_widget(qux_widget_id: str):
    # TODO: validation against allowlist
    return {"widget": qux_widget_id}

def handle_widget_v3(qux_widget_id):
    # uses qux_widget_id directly without any allowlist check
    return execute_query("SELECT * FROM widgets WHERE id = " + qux_widget_id)
