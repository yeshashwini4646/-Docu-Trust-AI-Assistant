// ==========================
// Upload PDF
// ==========================

async function uploadPDF() {

    const fileInput = document.getElementById("pdfFile");

    if (fileInput.files.length === 0) {
        alert("Please select a PDF file.");
        return;
    }

    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append("file", file);

    document.getElementById("uploadStatus").innerHTML =
        "⏳ Uploading PDF...";

    document.getElementById("logs").innerHTML =
        "📄 Upload Started...";

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/upload",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        document.getElementById("uploadStatus").innerHTML =
            "✅ PDF Uploaded Successfully";

        loadDocuments();

        document.getElementById("logs").innerHTML +=
            "<br>✅ PDF Uploaded";

        document.getElementById("logs").innerHTML +=
            "<br>✅ " + data.chunks_created + " Chunks Created";

        document.getElementById("logs").innerHTML +=
            "<br>✅ Stored in ChromaDB";

    } catch (error) {

        document.getElementById("uploadStatus").innerHTML =
            "❌ Upload Failed";

        document.getElementById("logs").innerHTML +=
            "<br>❌ Upload Failed";

        console.error(error);
    }
}


// ==========================
// Ask Question
// ==========================

async function askQuestion() {

    const questionInput =
        document.getElementById("question");

    const question =
        questionInput.value.trim();

    if (question === "") {
        alert("Please enter a question.");
        return;
    }

    const chatBox =
        document.getElementById("chatBox");

    // User Message
    chatBox.innerHTML += `
        <div class="user-msg">
            ${question}
        </div>
    `;

    document.getElementById("logs").innerHTML =
        "🔍 Question Received";

    document.getElementById("logs").innerHTML +=
        "<br>🔍 Searching ChromaDB...";

    // Loading Message
    chatBox.innerHTML += `
        <div class="ai-msg" id="loading">
            🤖 Thinking...
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/ask?question=${encodeURIComponent(question)}`
        );

        const data = await response.json();

        document.getElementById("logs").innerHTML +=
            "<br>✅ Relevant Chunks Retrieved";

        document.getElementById("logs").innerHTML +=
            "<br>🤖 Sending Context To Gemini";

        document.getElementById("logs").innerHTML +=
            "<br>✅ Answer Generated";

        document.getElementById("loading")?.remove();

        let sourceHTML = "";

        if (data.sources) {

            data.sources.forEach((source, index) => {

                const pdfName =
                    data.metadata?.[index]?.source ||
                    "Unknown PDF";

                sourceHTML += `
                    <div class="source-box">

                        <b>📄 ${pdfName}</b>

                        <br><br>

                        ${source.substring(0, 300)}

                    </div>
                `;
            });
        }

        chatBox.innerHTML += `
            <div class="ai-msg">

                ${data.answer.replace(/\n/g, "<br>")}

                <hr>

                <h4 class="source-title">
                    📌 Sources Used
                </h4>

                ${sourceHTML}

            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

        loadHistory();

    } catch (error) {

        document.getElementById("loading")?.remove();

        document.getElementById("logs").innerHTML +=
            "<br>❌ Error Occurred";

        chatBox.innerHTML += `
            <div class="ai-msg">
                ❌ Error getting response from server.
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

        console.error(error);
    }

    questionInput.value = "";
}


// ==========================
// Load Documents
// ==========================


async function loadDocuments() {

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/documents"
            );

        const data =
            await response.json();

        const documentList =
            document.getElementById(
                "documentList"
            );

        documentList.innerHTML = "";

        // Update PDF Count
        document.getElementById("pdfCount").innerText =
            data.documents.length;

        data.documents.forEach(doc => {

            documentList.innerHTML += `
                <div class="doc-item">
                    ✅ ${doc}
                </div>
            `;
        });

    }
    catch(error){

        console.error(error);

    }

}


// ==========================
// Load Chat History
// ==========================

async function loadHistory() {

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/history"
            );

        const data =
            await response.json();
document.getElementById("chatCount").innerText =
    data.length;
        const historyBox =
            document.getElementById(
                "historyBox"
            );

        if (!historyBox) return;

        let html = "";

        data.reverse().forEach(chat => {

            html += `
                <div class="history-item">

                    <b>Q:</b>
                    ${chat.question}

                    <br><br>

                    <b>A:</b>
                    ${chat.answer.substring(0, 100)}...

                </div>
            `;
        });

        historyBox.innerHTML = html;

    }
    catch(err){

        console.log(err);

    }

}


// ==========================
// On Page Load
// ==========================

window.onload = function(){

    loadDocuments();

    loadHistory();

};