// ============================================
//  Industrial Knowledge AI — Frontend Logic
// ============================================

const API_BASE = "http://127.0.0.1:8000";

// DOM Elements
const dropzone = document.getElementById("dropzone");
const fileInput = document.getElementById("fileInput");
const uploadProgress = document.getElementById("uploadProgress");
const uploadFileName = document.getElementById("uploadFileName");
const progressBar = document.getElementById("progressBar");
const progressStatus = document.getElementById("progressStatus");
const docName = document.getElementById("docName");
const docMeta = document.getElementById("docMeta");
const docStatusBadge = document.getElementById("docStatusBadge");
const chatForm = document.getElementById("chatForm");
const questionInput = document.getElementById("questionInput");
const sendBtn = document.getElementById("sendBtn");
const messagesContainer = document.getElementById("messagesContainer");
const welcomeScreen = document.getElementById("welcomeScreen");
const clearChat = document.getElementById("clearChat");
const chatStatusBadge = document.getElementById("chatStatusBadge");
const sidebarToggle = document.getElementById("sidebarToggle");
const sidebar = document.getElementById("sidebar");

let documentReady = false;

// ============================================
//  Sidebar Toggle (Mobile)
// ============================================

sidebarToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");

    // Toggle overlay
    let overlay = document.querySelector(".sidebar-overlay");
    if (!overlay) {
        overlay = document.createElement("div");
        overlay.className = "sidebar-overlay";
        document.body.appendChild(overlay);
        overlay.addEventListener("click", () => {
            sidebar.classList.remove("open");
            overlay.classList.remove("active");
        });
    }
    overlay.classList.toggle("active");
});

// ============================================
//  File Upload — Drag & Drop + Click
// ============================================

dropzone.addEventListener("click", () => fileInput.click());

dropzone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
});

dropzone.addEventListener("dragleave", () => {
    dropzone.classList.remove("dragover");
});

dropzone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    const file = e.dataTransfer.files[0];
    if (file && file.type === "application/pdf") {
        handleFileUpload(file);
    } else {
        showToast("Please upload a PDF file.", "error");
    }
});

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (file) {
        handleFileUpload(file);
    }
});

async function handleFileUpload(file) {
    // Show progress UI
    uploadFileName.textContent = file.name;
    uploadProgress.classList.add("active");
    progressBar.style.width = "0%";
    progressStatus.textContent = "Uploading...";
    progressStatus.className = "progress-status";

    // Simulate upload progress bar
    let progress = 0;
    const progressInterval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress > 85) progress = 85;
        progressBar.style.width = progress + "%";
    }, 300);

    try {
        const formData = new FormData();
        formData.append("file", file);

        const response = await fetch(`${API_BASE}/upload`, {
            method: "POST",
            body: formData,
        });

        clearInterval(progressInterval);

        if (!response.ok) {
            throw new Error(`Upload failed with status ${response.status}`);
        }

        const data = await response.json();

        // Success
        progressBar.style.width = "100%";
        progressStatus.textContent = "Indexed successfully!";
        progressStatus.className = "progress-status success";

        // Update document card
        docName.textContent = file.name;
        docMeta.textContent = formatFileSize(file.size);
        docStatusBadge.className = "doc-card-status ready";
        docStatusBadge.querySelector(".status-text").textContent = "Ready";

        documentReady = true;
        updateSendButton();

        // Hide progress after delay
        setTimeout(() => {
            uploadProgress.classList.remove("active");
        }, 3000);

    } catch (error) {
        clearInterval(progressInterval);
        progressBar.style.width = "100%";
        progressBar.style.background = "var(--accent-danger)";
        progressStatus.textContent = "Upload failed. Please try again.";
        progressStatus.className = "progress-status error";
        console.error("Upload error:", error);

        setTimeout(() => {
            uploadProgress.classList.remove("active");
            progressBar.style.background = "";
        }, 4000);
    }

    // Reset file input
    fileInput.value = "";
}

// ============================================
//  Chat Functionality
// ============================================

// Auto-resize textarea
questionInput.addEventListener("input", () => {
    questionInput.style.height = "auto";
    questionInput.style.height = Math.min(questionInput.scrollHeight, 120) + "px";
    updateSendButton();
});

// Enter to send, Shift+Enter for newline
questionInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        if (questionInput.value.trim() && documentReady) {
            chatForm.dispatchEvent(new Event("submit"));
        }
    }
});

function updateSendButton() {
    sendBtn.disabled = !questionInput.value.trim() || !documentReady;
}

chatForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const question = questionInput.value.trim();
    if (!question || !documentReady) return;

    // Hide welcome screen
    if (welcomeScreen) {
        welcomeScreen.style.display = "none";
    }

    // Add user message
    appendMessage("user", question);

    // Clear input
    questionInput.value = "";
    questionInput.style.height = "auto";
    updateSendButton();

    // Show typing indicator
    const typingId = showTypingIndicator();

    // Update status badge
    chatStatusBadge.textContent = "Processing";
    chatStatusBadge.className = "chat-header-badge processing";

    try {
        const response = await fetch(`${API_BASE}/chat?question=${encodeURIComponent(question)}`, {
            method: "POST",
        });

        if (!response.ok) {
            throw new Error(`Chat request failed with status ${response.status}`);
        }

        const data = await response.json();

        // Remove typing indicator
        removeTypingIndicator(typingId);

        // Add assistant message
        appendMessage("assistant", data.answer);

    } catch (error) {
        removeTypingIndicator(typingId);
        appendMessage("assistant", "Sorry, something went wrong. Please make sure the backend server is running and try again.");
        console.error("Chat error:", error);
    }

    // Reset status badge
    chatStatusBadge.textContent = "Ready";
    chatStatusBadge.className = "chat-header-badge";
});

// ============================================
//  Message Rendering
// ============================================

function appendMessage(role, content) {
    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role}`;

    const avatarInitial = role === "user" ? "U" : "AI";
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

    messageDiv.innerHTML = `
        <div class="message-avatar">${avatarInitial}</div>
        <div class="message-content">
            <div class="message-bubble">${formatMessageContent(content)}</div>
            <div class="message-time">${time}</div>
        </div>
    `;

    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

function formatMessageContent(text) {
    // Basic markdown-like formatting
    return text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
        .replace(/\*(.*?)\*/g, "<em>$1</em>")
        .replace(/`(.*?)`/g, "<code style='background:rgba(255,255,255,0.08);padding:2px 6px;border-radius:4px;font-size:0.82em;'>$1</code>")
        .replace(/\n/g, "<br>");
}

function showTypingIndicator() {
    const id = "typing-" + Date.now();
    const messageDiv = document.createElement("div");
    messageDiv.className = "message assistant";
    messageDiv.id = id;
    messageDiv.innerHTML = `
        <div class="message-avatar">AI</div>
        <div class="message-content">
            <div class="message-bubble">
                <div class="typing-indicator">
                    <span></span><span></span><span></span>
                </div>
            </div>
        </div>
    `;
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
    return id;
}

function removeTypingIndicator(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function scrollToBottom() {
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// ============================================
//  Clear Chat
// ============================================

clearChat.addEventListener("click", () => {
    // Remove all messages but keep welcome screen
    const messages = messagesContainer.querySelectorAll(".message");
    messages.forEach((msg) => msg.remove());

    // Show welcome screen again
    if (welcomeScreen) {
        welcomeScreen.style.display = "flex";
    }
});

// ============================================
//  Hint Cards (Quick Questions)
// ============================================

document.querySelectorAll(".hint-card").forEach((card) => {
    card.addEventListener("click", () => {
        const question = card.getAttribute("data-question");
        if (question && documentReady) {
            questionInput.value = question;
            updateSendButton();
            questionInput.focus();
        } else if (!documentReady) {
            showToast("Please upload a document first.", "warning");
        }
    });
});

// ============================================
//  Toast Notifications
// ============================================

function showToast(message, type = "info") {
    const existing = document.querySelector(".toast");
    if (existing) existing.remove();

    const toast = document.createElement("div");
    toast.className = "toast";

    const colors = {
        info: "var(--accent-primary)",
        success: "var(--accent-success)",
        error: "var(--accent-danger)",
        warning: "var(--accent-warning)",
    };

    toast.style.cssText = `
        position: fixed;
        bottom: 24px;
        right: 24px;
        padding: 12px 20px;
        background: var(--bg-surface);
        backdrop-filter: blur(16px);
        border: 1px solid var(--border-color);
        border-left: 3px solid ${colors[type] || colors.info};
        border-radius: var(--radius-md);
        color: var(--text-primary);
        font-size: 0.84rem;
        font-family: 'Inter', sans-serif;
        z-index: 100;
        animation: toastIn 0.35s ease;
        box-shadow: var(--shadow-lg);
    `;

    toast.textContent = message;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.animation = "fadeIn 0.3s ease reverse forwards";
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Add toast animation
const toastStyle = document.createElement("style");
toastStyle.textContent = `
    @keyframes toastIn {
        from { opacity: 0; transform: translateY(12px); }
        to { opacity: 1; transform: translateY(0); }
    }
`;
document.head.appendChild(toastStyle);

// ============================================
//  Utilities
// ============================================

function formatFileSize(bytes) {
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1048576) return (bytes / 1024).toFixed(1) + " KB";
    return (bytes / 1048576).toFixed(1) + " MB";
}

// ============================================
//  Initialization
// ============================================

// Check if there's an existing index (document already loaded)
async function checkExistingIndex() {
    try {
        // Try a lightweight request to see if server is up
        const response = await fetch(`${API_BASE}/docs`, { method: "GET" });
        // Even if this 404s, the server is running
    } catch (e) {
        // Server not available — that's fine, user will start it
    }
}

checkExistingIndex();
