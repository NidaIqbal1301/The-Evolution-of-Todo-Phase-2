import { NextRequest, NextResponse } from 'next/server';

// This is a mock implementation for demonstration
// In a real application, this would connect to your backend authentication service
export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const { email, password } = body;

    // Basic validation
    if (!email || !password) {
      return NextResponse.json(
        { error: 'Email and password are required' },
        { status: 400 }
      );
    }

    // Password strength validation
    if (password.length < 8) {
      return NextResponse.json(
        { error: 'Password must be at least 8 characters' },
        { status: 400 }
      );
    }

    // Email format validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      return NextResponse.json(
        { error: 'Please enter a valid email address' },
        { status: 400 }
      );
    }

    // In a real implementation, you would check if user already exists
    // and hash the password before storing it in the database
    // For this demo, we'll simulate successful registration

    // Simulate a delay to mimic API call
    await new Promise(resolve => setTimeout(resolve, 500));

    // Mock user data
    const user = {
      id: '2', // Different ID for new user
      email: email,
      name: email.split('@')[0], // Just for demo purposes
    };

    // In a real app, you would generate a JWT token
    // For this demo, we'll create a mock token
    const token = `mock-jwt-token-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;

    return NextResponse.json({
      success: true,
      user,
      token,
      message: 'Registration successful'
    });
  } catch (error) {
    console.error('Registration error:', error);
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    );
  }
}