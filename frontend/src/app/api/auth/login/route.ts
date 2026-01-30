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

    // In a real implementation, you would verify credentials against your database
    // For this demo, we'll simulate successful authentication
    // In a real app, you'd integrate with your backend authentication service

    // Simulate a delay to mimic API call
    await new Promise(resolve => setTimeout(resolve, 500));

    // Mock user data
    const user = {
      id: '1',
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
      message: 'Login successful'
    });
  } catch (error) {
    console.error('Login error:', error);
    return NextResponse.json(
      { error: 'Internal server error' },
      { status: 500 }
    );
  }
}