// Клиент HTTP-API Quiz Factory.
// В dev-режиме запросы идут по относительному /api и проксируются Vite
// на backend (см. vite.config.js). В проде базовый адрес можно задать
// переменной окружения VITE_API_URL.
import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || '/api',
  timeout: 60000,
})

/**
 * Постраничный список викторин.
 * @param {{ limit?: number, offset?: number, sort?: string }} params
 *   sort: 'easy_to_hard' (по умолчанию) | 'hard_to_easy' | 'level_first'
 * @returns {Promise<Array>}
 */
export async function fetchQuizzes({
  limit = 20,
  offset = 0,
  sort = 'easy_to_hard',
} = {}) {
  const { data } = await api.get('/quizzes', {
    params: { limit, offset, sort },
  })
  return data
}

/**
 * Викторина с вопросами (без правильных ответов).
 * @param {number} id
 * @returns {Promise<object>}
 */
export async function fetchQuiz(id) {
  const { data } = await api.get(`/quizzes/${id}`)
  return data
}

/**
 * Отправка ответов на проверку.
 * @param {number} id
 * @param {Array<{ question_id: number, selected: number }>} answers
 * @returns {Promise<object>}
 */
export async function submitQuiz(id, answers) {
  const { data } = await api.post(`/quizzes/${id}/submit`, { answers })
  return data
}

/**
 * Текущий уровень пользователя и последние записи журнала адаптации.
 * @returns {Promise<object>}
 */
export async function fetchLevel() {
  const { data } = await api.get('/level')
  return data
}

/**
 * Сброс уровня к 3 и очистка журнала адаптации.
 * @returns {Promise<object>}
 */
export async function resetProgress() {
  const { data } = await api.post('/reset')
  return data
}

export default api
