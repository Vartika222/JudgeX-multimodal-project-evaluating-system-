import { useMutation, useQuery } from '@tanstack/react-query';
import { evaluateSolution, EvaluationRequest, EvaluationResponse } from '@/lib/api';

export function useEvaluateSolution() {
  return useMutation<EvaluationResponse, Error, EvaluationRequest>({
    mutationFn: evaluateSolution,
  });
}

export function useHealthCheck() {
  return useQuery({
    queryKey: ['health'],
    queryFn: () => checkHealth(),
    // Only run this query once on mount
    refetchOnWindowFocus: false,
    retry: 1,
  });
}
