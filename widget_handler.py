"""Widget request handler (B test repo)."""

def handle_widget(qux_widget_id: str):
    return {"widget": qux_widget_id}

def handle_widget_v2(qux_widget_id: str, mode="default"):
    return {"widget": qux_widget_id, "mode": mode}
