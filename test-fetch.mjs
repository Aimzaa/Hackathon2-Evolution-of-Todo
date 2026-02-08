#!/usr/bin/env node

// Test script to simulate the Next.js API route call
const BACKEND_URL = 'http://127.0.0.1:8000';

async function testCall() {
  try {
    console.log('Testing registration call to backend...');

    const requestBody = {
      username: 'testuser5',
      email: 'test5@example.com',
      password: 'testpass123'
    };

    console.log('Sending request to:', `${BACKEND_URL}/auth/register`);
    console.log('Request body:', requestBody);

    const response = await fetch(`${BACKEND_URL}/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams(requestBody).toString(),
    });

    console.log('Response status:', response.status);
    console.log('Response headers:', [...response.headers.entries()]);

    const data = await response.json();
    console.log('Response data:', data);

  } catch (error) {
    console.error('Error in test call:', error);
  }
}

testCall();