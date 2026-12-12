import { api } from "./api";
import type { AuthTokens, User } from "@/types";

export async function login(username: string, password: string): Promise<AuthTokens> {
  const { data } = await api.post<AuthTokens>("/auth/login/", { username, password });
  localStorage.setItem("fls_access_token", data.access);
  localStorage.setItem("fls_refresh_token", data.refresh);
  return data;
}

export async function fetchMe(): Promise<User> {
  const { data } = await api.get<User>("/auth/me/");
  return data;
}

export async function logout(): Promise<void> {
  try {
    await api.post("/auth/logout/");
  } finally {
    localStorage.removeItem("fls_access_token");
    localStorage.removeItem("fls_refresh_token");
  }
}

export function isAuthenticated(): boolean {
  return Boolean(localStorage.getItem("fls_access_token"));
}
