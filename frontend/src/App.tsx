import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

// Create a client
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 60 * 1000, // 1 minute
      refetchOnWindowFocus: false,
    },
  },
})

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Router>
        <div className="min-h-screen bg-gray-50">
          <nav className="bg-white shadow-sm">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="flex justify-between h-16">
                <div className="flex items-center">
                  <h1 className="text-2xl font-bold text-primary-600">
                    🏋️‍♂️ HealthMate-AI
                  </h1>
                </div>
                <div className="flex items-center space-x-4">
                  <button className="btn-primary">
                    Sign In
                  </button>
                </div>
              </div>
            </div>
          </nav>
          
          <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="text-center py-16">
              <h2 className="text-4xl font-bold text-gray-900 mb-4">
                Your AI-Powered Health & Fitness Companion
              </h2>
              <p className="text-xl text-gray-600 mb-8">
                Get personalized workout routines, meal plans, and health insights
              </p>
              <button className="btn-primary text-lg px-8 py-3">
                Get Started
              </button>
            </div>
            
            <div className="grid md:grid-cols-3 gap-8 mt-16">
              <div className="card">
                <h3 className="text-xl font-semibold mb-3">🎯 Personalized Workouts</h3>
                <p className="text-gray-600">
                  AI-generated workout plans tailored to your fitness goals and level
                </p>
              </div>
              <div className="card">
                <h3 className="text-xl font-semibold mb-3">🥗 Smart Meal Planning</h3>
                <p className="text-gray-600">
                  Nutritionally balanced meal suggestions based on your dietary preferences
                </p>
              </div>
              <div className="card">
                <h3 className="text-xl font-semibold mb-3">💬 AI Health Coach</h3>
                <p className="text-gray-600">
                  Chat with our AI assistant for fitness advice and motivation
                </p>
              </div>
            </div>
          </main>
        </div>
      </Router>
    </QueryClientProvider>
  )
}

export default App
