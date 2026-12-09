
import React, { useEffect, useRef, useState } from "react";

export default function CameraInspection({ onCapture }) {
  const videoRef = useRef(null);
  const streamRef = useRef(null);

  const [cameraOn, setCameraOn] = useState(false);
  const [error, setError] = useState("");

  async function startCamera() {
    setError("");

    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: true,
        audio: false
      });

      streamRef.current = stream;
      videoRef.current.srcObject = stream;
      await videoRef.current.play();

      setCameraOn(true);
    } catch (err) {
      setError(
        "Unable to access camera. Check browser permission and camera availability."
      );
    }
  }

  function stopCamera() {
    streamRef.current?.getTracks().forEach(track => track.stop());
    streamRef.current = null;

    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }

    setCameraOn(false);
  }

  function captureImage() {
    const video = videoRef.current;

    if (!video || !video.videoWidth) {
      setError("Camera is not ready. Please try again.");
      return;
    }

    const canvas = document.createElement("canvas");

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const context = canvas.getContext("2d");
    context.drawImage(video, 0, 0);

    canvas.toBlob(blob => {
      if (!blob) {
        setError("Unable to capture image.");
        return;
      }

      const imageFile = new File(
        [blob],
        `camera-inspection-${Date.now()}.jpg`,
        { type: "image/jpeg" }
      );

      onCapture(imageFile);
      setError("");
    }, "image/jpeg", 0.90);
  }

  useEffect(() => {
    return () => {
      streamRef.current?.getTracks().forEach(track => track.stop());
    };
  }, []);

  return (
    <section style={{
      marginTop: "20px",
      padding: "16px",
      border: "1px solid #dbe3ed",
      borderRadius: "12px"
    }}>
      <h3>Camera Inspection</h3>

      <p>Capture a bottle image using your laptop camera.</p>

      <video
        ref={videoRef}
        autoPlay
        muted
        playsInline
        style={{
          display: cameraOn ? "block" : "none",
          width: "100%",
          maxWidth: "480px",
          borderRadius: "10px",
          background: "#111"
        }}
      />

      <div style={{
        display: "flex",
        flexWrap: "wrap",
        gap: "10px",
        marginTop: "12px"
      }}>
        {!cameraOn ? (
          <button type="button" onClick={startCamera}>
            Start Camera
          </button>
        ) : (
          <>
            <button type="button" onClick={captureImage}>
              Capture Bottle
            </button>

            <button type="button" onClick={stopCamera}>
              Stop Camera
            </button>
          </>
        )}
      </div>

      {error && (
        <p style={{ color: "red" }}>{error}</p>
      )}
    </section>
  );
}