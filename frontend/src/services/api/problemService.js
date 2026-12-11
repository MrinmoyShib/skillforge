import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

export const problemService = {
  getProblems: async (params = {}) => {
    return await axiosClient.get(ENDPOINTS.PROBLEMS, { params });
  },

  getProblemBySlug: async (slug) => {
    return await axiosClient.get(`${ENDPOINTS.PROBLEMS}${slug}/`);
  },

  getCategories: async () => {
    return await axiosClient.get(ENDPOINTS.CATEGORIES);
  },

  getTags: async () => {
    return await axiosClient.get(ENDPOINTS.TAGS);
  },

  getChapters: async (track = 'python') => {
    return await axiosClient.get(ENDPOINTS.CHAPTERS, { params: { track } });
  },

  reportBrokenVideo: async (videoId) => {
    return await axiosClient.post(ENDPOINTS.VIDEO_REPORT(videoId));
  },
};

