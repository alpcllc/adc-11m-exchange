import { useState, useEffect } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { Select } from "@/components/ui/select";

export default function ADCLLMExchange() {
  const [userInput, setUserInput] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);
  const [selectedTopic, setSelectedTopic] = useState("GeneralBot");

  const topicPrompts = {
    GeneralBot: "You are a helpful assistant.",
    LegalBot: "You are an expert legal advisor providing accurate but non-binding legal guidance.",
    RealEstateBot: "You are a knowledgeable real estate assistant who helps clients with property-related questions.",
    HealthcareBot: "You are a professional healthcare assistant offering general medical insights.",
  };

  const handleSend = async () => {
    if (!userInput.trim()) return;
    setLoading(true);
    try {
      const llmResponse = await fetch("/api/llm", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: userInput,
          systemPrompt: topicPrompts[selectedTopic],
        }),
      });

      const data = await llmResponse.json();
      setResponse(data.reply);
    } catch (err) {
      console.error("Error talking to LLM:", err);
      setResponse("Sorry, something went wrong.");
    }
    setLoading(false);
  };

  const handleVoiceInput = () => {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setUserInput(transcript);
    };

    recognition.onerror = (event) => {
      console.error("Voice recognition error", event);
    };

    recognition.start();
  };

  useEffect(() => {
    const script = document.createElement("script");
    script.src = "https://elevenlabs.io/convai-widget/index.js";
    script.async = true;
    script.type = "text/javascript";
    document.body.appendChild(script);
  }, []);

  return (
    <div className="min-h-screen bg-white p-4 flex flex-col items-center">
      <h1 className="text-3xl font-bold mb-6">ADC LLM Topical Exchange</h1>

      <div className="mb-4 w-full max-w-xl">
        <label className="block mb-2 font-medium">Select a Client/Topic:</label>
        <select
          className="w-full p-2 border rounded"
          value={selectedTopic}
          onChange={(e) => setSelectedTopic(e.target.value)}
        >
          <option value="GeneralBot">General Assistant</option>
          <option value="LegalBot">LegalBot</option>
          <option value="RealEstateBot">RealEstateBot</option>
          <option value="HealthcareBot">HealthcareBot</option>
        </select>
      </div>

      <Card className="w-full max-w-xl">
        <CardContent className="p-4">
          <Input
            placeholder="Type your message or use voice input..."
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSend()}
            className="mb-4"
          />
          <div className="flex gap-4">
            <Button onClick={handleSend} disabled={loading}>
              {loading ? "Thinking..." : "Send"}
            </Button>
            <Button variant="outline" onClick={handleVoiceInput}>
              🎤 Speak
            </Button>
          </div>
          {response && (
            <div className="mt-4 text-gray-700 whitespace-pre-wrap">
              <strong>Response:</strong> {response}
            </div>
          )}
        </CardContent>
      </Card>

      {/* ElevenLabs Convai Widget */}
      <div className="mt-10 w-full max-w-xl">
        <elevenlabs-convai agent-id="XX9VPpfQTHxsOkgt4pdR"></elevenlabs-convai>
      </div>
    </div>
  );
}
