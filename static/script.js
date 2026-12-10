

// =====================================
// SELECT HTML ELEMENTS
// =====================================

const camera = document.querySelector("#camera");

const startButton = document.querySelector("#startCamera");
const stopButton = document.querySelector("#stopCamera");
const detectButton = document.querySelector("#detectEmotion");

const status = document.querySelector("#cameraStatus");

const emotion = document.querySelector("#emotion");
const emotionIcon = document.querySelector("#emotionIcon");
const emotionMessage = document.querySelector("#emotionMessage");

const musicGrid = document.querySelector(".music-grid");
const musicHeading = document.querySelector(".music-section h2");
const musicDescription = document.querySelector(".music-section > p");

let cameraStream = null;


// =====================================
// START CAMERA
// =====================================

startButton.addEventListener("click", async function () {

    try {

        if (!navigator.mediaDevices ||
            !navigator.mediaDevices.getUserMedia) {

            throw new Error(
                "Camera API unavailable. Open the website using localhost or HTTPS."
            );

        }

        // Stop any previous camera stream
        if (cameraStream) {
            cameraStream.getTracks().forEach(track => track.stop());
        }

        status.innerText = "Requesting camera permission...";

        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: {
                facingMode: "user"
            },
            audio: false
        });

        // Connect camera stream to video
        camera.srcObject = cameraStream;

        // Wait for video to become ready
        await new Promise(function (resolve, reject) {

            camera.onloadedmetadata = resolve;

            camera.onerror = reject;

        });

        // Start video playback
        await camera.play();

        status.innerText = "Camera is running successfully!";

    } catch (error) {

        console.error("Camera Error:", error);

        if (error.name === "NotAllowedError") {
            status.innerText = "Camera permission denied. Allow camera access in Chrome.";
        }
        else if (error.name === "NotFoundError") {
            status.innerText = "No camera found on this device.";
        }
        else if (error.name === "NotReadableError") {
            status.innerText = "Camera is being used by another application.";
        }
        else {
            status.innerText = error.message || "Unable to start camera.";
        }

        cameraStream = null;

    }

});


// =====================================
// STOP CAMERA
// =====================================

stopButton.addEventListener("click", function () {

    if (cameraStream) {

        cameraStream.getTracks().forEach(track => track.stop());

        camera.srcObject = null;
        cameraStream = null;

        status.innerText = "Camera stopped.";

    } else {

        status.innerText = "Camera is already stopped.";

    }

});


// =====================================
// DISPLAY MUSIC RECOMMENDATIONS
// =====================================

function displayRecommendations(recommendation) {

    musicHeading.innerText =
        recommendation.emoji + " " + recommendation.category;

    musicDescription.innerText =
        recommendation.description;

    musicGrid.innerHTML = "";

    recommendation.songs.forEach(function (song) {

        const card = document.createElement("div");
        card.className = "music-card";

        const cover = document.createElement("div");
        cover.className = "music-cover";
        cover.innerText = recommendation.emoji;

        const title = document.createElement("h3");
        title.innerText = song.title;

        const artist = document.createElement("p");
        artist.innerText = song.artist;

        // Create audio player
        const audio = document.createElement("audio");
        audio.controls = true;
        audio.preload = "none";

        const source = document.createElement("source");
        source.src = song.audio;
        source.type = "audio/mpeg";

        audio.appendChild(source);

        audio.addEventListener("error", function () {
            console.error("Audio file could not be loaded:", song.audio);
        });

        card.appendChild(cover);
        card.appendChild(title);
        card.appendChild(artist);
        card.appendChild(audio);

        musicGrid.appendChild(card);

    });

}


// =====================================
// DETECT EMOTION
// =====================================

detectButton.addEventListener("click", async function () {

    if (!cameraStream) {

        status.innerText = "Please start the camera first.";

        return;

    }

    if (camera.readyState < 2 || camera.videoWidth === 0) {

        status.innerText = "Camera is not ready. Please wait.";

        return;

    }

    try {

        detectButton.disabled = true;

        status.innerText = "Analyzing your emotion...";

        emotion.innerText = "Analyzing...";
        emotionMessage.innerText = "Please wait.";

        // Create canvas
        const canvas = document.createElement("canvas");

        canvas.width = camera.videoWidth;
        canvas.height = camera.videoHeight;

        const context = canvas.getContext("2d");

        // Capture webcam image
        context.drawImage(
            camera,
            0,
            0,
            canvas.width,
            canvas.height
        );

        // Convert canvas to image
        const imageBlob = await new Promise(resolve => {

            canvas.toBlob(resolve, "image/jpeg", 0.9);

        });

        if (!imageBlob) {

            throw new Error("Image capture failed.");

        }

        // Prepare image for Flask
        const formData = new FormData();

        formData.append(
            "image",
            imageBlob,
            "captured_image.jpg"
        );

        // Send image to emotion API
        const response = await fetch("/detect-emotion", {

            method: "POST",
            body: formData

        });

        const data = await response.json();

        if (!response.ok || !data.success) {

            throw new Error(data.error || "Emotion detection failed.");

        }

        const detectedEmotion = data.emotion.toLowerCase();

        // Display detected emotion
        const emojis = {
            happy: "😊",
            sad: "😢",
            angry: "😠",
            fear: "😨",
            surprise: "😲",
            disgust: "🤢",
            neutral: "😐"
        };

        emotion.innerText = detectedEmotion.toUpperCase();

        emotionIcon.innerText =
            emojis[detectedEmotion] || "🙂";

        emotionMessage.innerText =
            "Emotion detected successfully!";

        status.innerText = "Emotion detected! Finding music...";


        // =====================================
        // REQUEST MUSIC RECOMMENDATIONS
        // =====================================

        const musicResponse = await fetch("/recommend-music", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                emotion: detectedEmotion
            })

        });

        const musicData = await musicResponse.json();

        if (!musicResponse.ok || !musicData.success) {

            throw new Error(
                musicData.error || "Music recommendation failed."
            );

        }

        // Display recommended songs
        displayRecommendations(musicData.recommendation);

        status.innerText =
            "Emotion detected and music recommended successfully!";

    } catch (error) {

        console.error("Detection Error:", error);

        status.innerText = error.message;

        if (emotion.innerText === "Analyzing...") {

            emotion.innerText = "Detection Failed";

            emotionMessage.innerText =
                "Please try again with a clear face.";

        }

    } finally {

        detectButton.disabled = false;

    }

});


