import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import re
from collections import Counter
import string


class AINotesSummarizer:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_widgets()

    def setup_window(self):
        self.root.title("AI Note Summarizer")
        self.root.geometry("900x700")
        self.root.configure(bg='lightgray')

        style = ttk.Style()
        style.theme_use('clam')

        # Custom colors using color names
        self.colors = {
            'primary': 'steelblue',
            'secondary': 'mediumpurple',
            'success': 'forestgreen',
            'warning': 'orange',
            'background': 'lightgray',
            'card': 'white',
            'text_dark': 'darkslategray',
            'text_light': 'gray'
        }

    def create_widgets(self):
        main_frame = tk.Frame(self.root, bg=self.colors['background'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Title
        title_frame = tk.Frame(main_frame, bg=self.colors['background'])
        title_frame.pack(fill=tk.X, pady=(0, 20))

        title_label = tk.Label(
            title_frame,
            text="🤖 AI Note Summarizer",
            font=('Helvetica', 24, 'bold'),
            bg=self.colors['background'],
            fg=self.colors['primary']
        )
        title_label.pack()

        subtitle_label = tk.Label(
            title_frame,
            text="Paste your text and get intelligent summaries instantly",
            font=('Helvetica', 12),
            bg=self.colors['background'],
            fg=self.colors['text_light']
        )
        subtitle_label.pack()

        # Input section
        input_frame = tk.LabelFrame(
            main_frame,
            text="📝 Input Text",
            font=('Helvetica', 12, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=2
        )
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Text input area
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=10,
            font=('Helvetica', 11),
            bg='white',
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=1,
            padx=10,
            pady=10,
            wrap=tk.WORD
        )
        self.input_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Control buttons
        control_frame = tk.Frame(main_frame, bg=self.colors['background'])
        control_frame.pack(fill=tk.X, pady=10)

        # Summary length selection
        length_frame = tk.Frame(control_frame, bg=self.colors['background'])
        length_frame.pack(side=tk.LEFT, padx=(0, 20))

        length_label = tk.Label(
            length_frame,
            text="Summary Length:",
            font=('Helvetica', 10, 'bold'),
            bg=self.colors['background'],
            fg=self.colors['text_dark']
        )
        length_label.pack(side=tk.LEFT, padx=(0, 10))

        self.length_var = tk.StringVar(value="3")
        length_combo = ttk.Combobox(
            length_frame,
            textvariable=self.length_var,
            values=["2", "3", "4", "5", "6"],
            width=5,
            state="readonly"
        )
        length_combo.pack(side=tk.LEFT)

        sentences_label = tk.Label(
            length_frame,
            text="sentences",
            font=('Helvetica', 10),
            bg=self.colors['background'],
            fg=self.colors['text_light']
        )
        sentences_label.pack(side=tk.LEFT, padx=(5, 0))

        button_frame = tk.Frame(control_frame, bg=self.colors['background'])
        button_frame.pack(side=tk.RIGHT)

        # Summarize button
        summarize_btn = tk.Button(
            button_frame,
            text="✨ Summarize",
            command=self.summarize_text,
            bg=self.colors['primary'],
            fg='white',
            font=('Helvetica', 11, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2'
        )
        summarize_btn.pack(side=tk.LEFT, padx=(0, 10))

        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_all,
            bg=self.colors['warning'],
            fg='white',
            font=('Helvetica', 11, 'bold'),
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor='hand2'
        )
        clear_btn.pack(side=tk.LEFT)

        # Output section
        output_frame = tk.LabelFrame(
            main_frame,
            text="📋 Summary",
            font=('Helvetica', 12, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=2
        )
        output_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        # Summary output area
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            height=8,
            font=('Helvetica', 11),
            bg='lightyellow',
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=1,
            padx=10,
            pady=10,
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Statistics frame
        stats_frame = tk.Frame(main_frame, bg=self.colors['background'])
        stats_frame.pack(fill=tk.X, pady=(10, 0))

        self.stats_label = tk.Label(
            stats_frame,
            text="Ready to summarize your text!",
            font=('Helvetica', 10),
            bg=self.colors['background'],
            fg=self.colors['text_light']
        )
        self.stats_label.pack()

    def preprocess_text(self, text):
        """Clean and preprocess the input text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text.strip())
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return sentences

    def calculate_word_frequency(self, sentences):
        """Calculate word frequency for scoring"""
        # Combine all sentences
        text = ' '.join(sentences).lower()
        # Remove punctuation and split into words
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text)

        # Common stop words to filter out
        stop_words = {
            'the', 'and', 'are', 'was', 'were', 'been', 'have', 'has', 'had',
            'will', 'would', 'could', 'should', 'may', 'might', 'can', 'must',
            'this', 'that', 'these', 'those', 'with', 'from', 'they', 'them',
            'their', 'there', 'where', 'when', 'what', 'who', 'how', 'why',
            'but', 'not', 'for', 'you', 'your', 'our', 'his', 'her', 'its'
        }

        # Filter out stop words
        words = [word for word in words if word not in stop_words]

        # Calculate frequency
        word_freq = Counter(words)
        return word_freq

    def score_sentences(self, sentences, word_freq):
        """Score sentences based on word frequency"""
        sentence_scores = []

        for sentence in sentences:
            words = re.findall(r'\b[a-zA-Z]{3,}\b', sentence.lower())
            score = sum(word_freq.get(word, 0) for word in words) 
            if len(words) > 0:
                score = score / len(words)  # Average score
            sentence_scores.append((sentence, score))

        return sentence_scores

    def summarize_text(self):
        """Main summarization function"""
        input_text = self.input_text.get("1.0", tk.END).strip()

        if not input_text:
            messagebox.showwarning(
                "Warning", "Please enter some text to summarize!")
            return

        try:
            # Get desired summary length
            summary_length = int(self.length_var.get())

            # Preprocess text
            sentences = self.preprocess_text(input_text)

            if len(sentences) < 2:
                messagebox.showinfo(
                    "Info", "Text is too short to summarize effectively.")
                return

            # If text is already short, just display it
            if len(sentences) <= summary_length:
                summary = '. '.join(sentences) + '.'
            else:
                # Calculate word frequency
                word_freq = self.calculate_word_frequency(sentences)

                # Score sentences
                sentence_scores = self.score_sentences(sentences, word_freq)

                # Sort by score and take top sentences
                top_sentences = sorted(sentence_scores, key=lambda x: x[1], reverse=True)[
                    :summary_length]

                # Sort selected sentences by original order
                original_order = []
                for sentence, score in top_sentences:
                    original_index = sentences.index(sentence)
                    original_order.append((original_index, sentence))

                original_order.sort(key=lambda x: x[0])
                summary_sentences = [sentence for index,
                                     sentence in original_order]
                summary = '. '.join(summary_sentences) + '.'

            # Display summary
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", summary)
            self.output_text.config(state=tk.DISABLED)

            # Update statistics
            original_words = len(input_text.split())
            summary_words = len(summary.split())
            reduction = ((original_words - summary_words) /
                         original_words) * 100

            stats_text = f"Original: {len(sentences)} sentences, {original_words} words | "
            stats_text += f"Summary: {summary_length} sentences, {summary_words} words | "
            stats_text += f"Reduced by: {reduction:.1f}%"

            self.stats_label.config(text=stats_text, fg=self.colors['success'])

        except Exception as e:
            messagebox.showerror(
                "Error", f"An error occurred during summarization: {str(e)}")

    def clear_all(self):
        """Clear all text areas"""
        self.input_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.stats_label.config(
            text="Ready to summarize your text!", fg=self.colors['text_light'])


def main():
    root = tk.Tk()
    app = AINotesSummarizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
