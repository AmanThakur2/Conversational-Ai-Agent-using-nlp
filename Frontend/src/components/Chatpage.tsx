import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { FaFeatherAlt } from 'react-icons/fa';
import axios from 'axios';
import logo from '../assets/icon-removebg-preview.png';
import './Chatpage.css';

const ChatPage: React.FC = () => {
  const [messages, setMessages] = useState([
    { text: 'Hello! How can I help you today?', sender: 'bot' },
  ]);
  const [inputValue, setInputValue] = useState('');
  const [loading, setLoading] = useState(false); // optional, to show typing indicator

  const handleSendMessage = async () => {
    if (inputValue.trim() === '') return;

    // Add user's message
    setMessages((prev) => [...prev, { text: inputValue, sender: 'user' }]);
    const userText = inputValue;
    setInputValue('');
    setLoading(true);

    try {
      // Call backend API
      const response = await axios.post('http://127.0.0.1:5000/chat', {
        user_input: userText,
      });

      const botReply = response.data.bot_response;

      // Add bot response
      setMessages((prev) => [...prev, { text: botReply, sender: 'bot' }]);
    } catch (error) {
      console.error('Error calling backend:', error);
      setMessages((prev) => [
        ...prev,
        { text: 'Oops! Something went wrong.', sender: 'bot' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-page">
      <header className="mh-navbar">
        <div className="mh-brand">
          <img src={logo} alt="Mindfull Haven logo" className="mh-logo" />
          <span className="mh-title">Mindfull Haven</span>
        </div>
        <nav className="mh-nav">
          <Link to="/" className="mh-link">Home</Link>
          <Link to="/about" className="mh-link">About Us</Link>
          <Link to="/diary" className="mh-link">Diary Writing</Link>
          <Link to="/resources" className="mh-link">Resources</Link>
          <a href="/#contact" className="mh-link">Contact Us</a>
          <a href="/#login" className="mh-btn">Login</a>
        </nav>
      </header>
      <div className="chat-container">
        <div className="chat-messages">
          {messages.map((message, index) => (
            <div key={index} className={`message-wrapper message-${message.sender}`}>
              {message.sender === 'bot' ? (
                <>
                  <div className="bot-icon"><FaFeatherAlt /></div>
                  <div className="message bot">{message.text}</div>
                </>
              ) : (
                <div className="message user">{message.text}</div>
              )}
            </div>
          ))}
          {loading && (
            <div className="message-wrapper message-bot">
              <div className="bot-icon"><FaFeatherAlt /></div>
              <div className="message bot">Typing...</div>
            </div>
          )}
        </div>
        <div className="chat-input-container">
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder="Type your message..."
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
          />
          <button onClick={handleSendMessage}>&#10148;</button>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;
