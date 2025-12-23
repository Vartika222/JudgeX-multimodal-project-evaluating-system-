import { useState } from 'react';
import { useEvaluateSolution, useHealthCheck } from '@/hooks/useEvaluation';

export function EvaluationForm() {
  const [problem, setProblem] = useState('');
  const [solution, setSolution] = useState('');
  const { mutate: evaluate, isPending, error, data } = useEvaluateSolution();
  const { data: healthData, isError: healthError } = useHealthCheck();

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    evaluate({ problem, solution });
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-md">
      <h2 className="text-2xl font-bold mb-4">Evaluate Solution</h2>
      
      <div className="mb-4 p-4 rounded-md bg-blue-50 text-blue-800">
        <p className="font-medium">Backend Status:</p>
        {healthError ? (
          <p className="text-red-600">Backend is not available</p>
        ) : healthData ? (
          <p>Backend is {healthData.status}</p>
        ) : (
          <p>Checking backend status...</p>
        )}
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label htmlFor="problem" className="block text-sm font-medium text-gray-700">
            Problem Statement
          </label>
          <textarea
            id="problem"
            value={problem}
            onChange={(e) => setProblem(e.target.value)}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            rows={3}
            required
          />
        </div>

        <div>
          <label htmlFor="solution" className="block text-sm font-medium text-gray-700">
            Your Solution
          </label>
          <textarea
            id="solution"
            value={solution}
            onChange={(e) => setSolution(e.target.value)}
            className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            rows={6}
            required
          />
        </div>

        <button
          type="submit"
          disabled={isPending}
          className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50"
        >
          {isPending ? 'Evaluating...' : 'Evaluate'}
        </button>

        {error && (
          <div className="p-4 text-red-700 bg-red-100 rounded-md">
            Error: {error.message}
          </div>
        )}

        {data && (
          <div className="mt-4 p-4 bg-gray-50 rounded-md">
            <h3 className="text-lg font-medium mb-2">Evaluation Results</h3>
            <p><span className="font-medium">Score:</span> {(data.score * 100).toFixed(1)}%</p>
            <p className="mt-2"><span className="font-medium">Feedback:</span> {data.feedback}</p>
          </div>
        )}
      </form>
    </div>
  );
}
