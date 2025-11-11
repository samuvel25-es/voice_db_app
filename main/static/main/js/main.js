document.addEventListener("DOMContentLoaded", () => {
  // --- Highlight active nav links ---
  const links = document.querySelectorAll("nav a");
  links.forEach(a => {
    if (a.href === location.href || location.href.includes(a.getAttribute("href"))) {
      a.classList.add("active");
      a.style.textDecoration = "underline";
    }
  });

  // --- Mic button logic ---
  const micBtn = document.querySelector("#mic-btn");
  const transcriptBox = document.querySelector("#transcript");

  if (!micBtn || !transcriptBox) return;

  // Initialize speech recognition
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    alert("Your browser does not support Speech Recognition.");
    return;
  }
  const recognition = new SpeechRecognition();
  recognition.lang = "en-US";
  recognition.interimResults = false;

  // Start recognition on button click
  micBtn.addEventListener("click", () => {
    recognition.start();
    micBtn.classList.add("listening");
  });

  // When speech is recognized
  recognition.onresult = (event) => {
    const text = event.results[0][0].transcript;
    transcriptBox.value = text;

    // Send to backend
    const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    fetch("/process_voice/", {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
        "X-CSRFToken": csrftoken
      },
      body: `transcript=${encodeURIComponent(text)}`
    })
    .then(res => res.json())
    .then(data => {
      console.log("Backend response:", data);
      alert(`Action: ${data.action}`);
      micBtn.classList.remove("listening");
    })
    .catch(err => {
      console.error("Error sending voice:", err);
      micBtn.classList.remove("listening");
    });
  };

  // Stop listening if user leaves mic
  recognition.onend = () => {
    micBtn.classList.remove("listening");
  };

  recognition.onerror = (event) => {
    console.error("Speech recognition error:", event.error);
    micBtn.classList.remove("listening");
  };
});
