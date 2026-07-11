"""
=========================================================
AI Model Manager
=========================================================

Loads Hugging Face models only once.

Responsibilities
----------------
- Load Qwen2.5 Instruct
- Load BGE Embedding Model
- Generate LLM responses
- Generate embeddings
- Generate JSON responses
- Batch embeddings
- Warmup models
"""

import json
import re

import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM
)

from sentence_transformers import SentenceTransformer

from app.core.config import (
    LLM_MODEL,
    EMBEDDING_MODEL,
)

from app.utils.logger import logger


class ModelManager:

    _instance = None

    def __new__(cls):

        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):

        if hasattr(self, "_initialized"):
            return

        # --------------------------------------------------
        # Device
        # --------------------------------------------------

        self.device = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        logger.info(f"Using Device : {self.device}")

        # --------------------------------------------------
        # Load Tokenizer
        # --------------------------------------------------

        logger.info("Loading Tokenizer...")

        self.tokenizer = AutoTokenizer.from_pretrained(
            LLM_MODEL
        )

        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token

        # --------------------------------------------------
        # Load LLM
        # --------------------------------------------------

        logger.info("Loading Qwen Model...")

        self.llm = AutoModelForCausalLM.from_pretrained(
            LLM_MODEL,
            torch_dtype=torch.float32
        )

        self.llm.to(self.device)

        self.llm.eval()

        # --------------------------------------------------
        # Load Embedding Model
        # --------------------------------------------------

        logger.info("Loading Embedding Model...")

        self.embedding_model = SentenceTransformer(
            EMBEDDING_MODEL,
            device=self.device
        )

        logger.info("All AI Models Loaded Successfully.")

        self._initialized = True

    # =====================================================
    # Generate Text
    # =====================================================

    def generate(
        self,
        prompt: str,
        max_tokens: int = 512,
        temperature: float = 0.2,
    ) -> str:

        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ]

        formatted_prompt = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        inputs = self.tokenizer(
            formatted_prompt,
            return_tensors="pt"
        ).to(self.device)

        with torch.inference_mode():

            outputs = self.llm.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=temperature,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id
            )

        generated_tokens = outputs[0][inputs.input_ids.shape[1]:]

        response = self.tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True
        )

        return response.strip()

    # =====================================================
    # Generate JSON
    # =====================================================

    def generate_json(self, prompt: str):

        response = self.generate(prompt)

        # First try direct JSON parsing

        try:
            return json.loads(response)

        except Exception:
            pass

        # Try extracting JSON block

        match = re.search(
            r'(\{.*\}|\[.*\])',
            response,
            re.DOTALL
        )

        if match:

            try:

                return json.loads(match.group(1))

            except Exception:

                pass

        logger.warning("Failed to parse JSON from LLM response.")

        return []

    # =====================================================
    # Single Embedding
    # =====================================================

    def embed(self, text: str):

        return self.embedding_model.encode(

            text,

            convert_to_numpy=True,

            normalize_embeddings=True,

            show_progress_bar=False

        )

    # =====================================================
    # Batch Embedding
    # =====================================================

    def embed_batch(self, texts):

        return self.embedding_model.encode(

            texts,

            convert_to_numpy=True,

            normalize_embeddings=True,

            show_progress_bar=False

        )

    # =====================================================
    # Similarity
    # =====================================================

    def similarity(
        self,
        embedding1,
        embedding2
    ):

        return float(embedding1 @ embedding2)

    # =====================================================
    # Embedding Dimension
    # =====================================================

    def embedding_dimension(self):

        return len(self.embed("test"))

    # =====================================================
    # Warmup
    # =====================================================

    def warmup(self):

        logger.info("Running AI Warmup...")

        _ = self.generate("Hello")

        _ = self.embed("Hello")

        logger.info("Warmup Complete.")


# ---------------------------------------------------------
# Global Instance
# ---------------------------------------------------------

model_manager = ModelManager()