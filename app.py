
import gradio as gr

def neurovision_app(image):
    if image is None:
        return None, "Upload an MRI image first.", {}

    predicted_class, probabilities = predict_mri(image)
    heatmap, _ = generate_gradcam(image)

    # Add your existing Grad-CAM display code here
    return None, "Predicted research class: " + predicted_class, probabilities
