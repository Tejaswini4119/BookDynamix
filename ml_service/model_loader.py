import joblib
import os
import xgboost as xgb
import logging

logger = logging.getLogger("ml_service")

class ModelLoader:
    def __init__(self, model_path: str = "model.pkl"):
        self.model_path = model_path
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            try:
                self.model = joblib.load(self.model_path)
                logger.info(f"Loaded model from {self.model_path}")
            except Exception as e:
                logger.error(f"Failed to load model: {e}")
                self.model = None
        else:
            logger.warning(f"Model file {self.model_path} not found. Using fallback logic.")
            self.model = None

    def predict(self, features_df):
        """
        Returns predicted price.
        If model exists, uses it. 
        Else, uses a simple heuristic fallback (e.g. average competitor price).
        """
        if self.model:
            try:
                # Ensure feature order matches training
                # For xgboost, we might need DMatrix if loaded raw, 
                # but joblib usually saves the sklearn wrapper.
                return self.model.predict(features_df)[0]
            except Exception as e:
                logger.error(f"Prediction error: {e}")
                return self._fallback(features_df)
        else:
            return self._fallback(features_df)

    def _fallback(self, df):
        """
        STRICT MODE: No fallback allowed.
        If we reach here, it means the Real AI Model failed to load.
        """
        raise RuntimeError("CRITICAL ERROR: Real AI Model (model.pkl) is not loaded! The system refuses to use fake data.")
