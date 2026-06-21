"""Widget request handler (B test repo)."""

def handle_widget(qux_widget_id: str):
    # TODO: validation against allowlist
    return {"widget": qux_widget_id}
