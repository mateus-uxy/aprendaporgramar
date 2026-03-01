// Script gerador de arquivos para o projeto aprendajava
// Execute: node gerar_backend.js

const fs = require('fs');
const path = require('path');

const base = 'C:/Users/Servidor/Desktop/aprendajava/backend/src';

fs.mkdirSync(base + '/lib', { recursive: true });
fs.mkdirSync(base + '/routes', { recursive: true });
fs.mkdirSync(base + '/middleware', { recursive: true });

// lib/prisma.ts
fs.writeFileSync(base + '/lib/prisma.ts', [
    "import { PrismaClient } from '@prisma/client';",
    "const prisma = new PrismaClient();",
    "export default prisma;"
].join('\n'), 'utf8');

// src/server.ts
fs.writeFileSync(base + '/server.ts', [
    "import express from 'express';",
    "import cors from 'cors';",
    "import dotenv from 'dotenv';",
    "import authRoutes from './routes/auth';",
    "import trackRoutes from './routes/tracks';",
    "import userRoutes from './routes/users';",
    "dotenv.config();",
    "const app = express();",
    "const PORT = process.env.PORT || 3001;",
    "app.use(cors({ origin: ['http://localhost:3000'], credentials: true }));",
    "app.use(express.json());",
    "app.use('/api/auth', authRoutes);",
    "app.use('/api/tracks', trackRoutes);",
    "app.use('/api/users', userRoutes);",
    "app.get('/api/health', (_: any, r: any) => r.json({ status: 'ok' }));",
    "app.listen(PORT, () => console.log('Backend rodando na porta ' + PORT));"
].join('\n'), 'utf8');

// routes/auth.ts
fs.writeFileSync(base + '/routes/auth.ts', [
    "import { Router, Request, Response } from 'express';",
    "import bcrypt from 'bcrypt';",
    "import jwt from 'jsonwebtoken';",
    "import prisma from '../lib/prisma';",
    "const router = Router();",
    "const SECRET = process.env.JWT_SECRET || 'secret';",
    "router.post('/register', async (req: Request, res: Response) => {",
    "  try {",
    "    const { name, email, password } = req.body;",
    "    if (!name || !email || !password) return res.status(400).json({ error: 'Campos obrigatorios' });",
    "    const existing = await prisma.user.findUnique({ where: { email } });",
    "    if (existing) return res.status(409).json({ error: 'Email ja cadastrado' });",
    "    const hash = await bcrypt.hash(password, 10);",
    "    const user = await prisma.user.create({ data: { name, email, password: hash }, select: { id: true, name: true, email: true, role: true, plan: true, xp: true, level: true } });",
    "    const token = jwt.sign({ userId: user.id, role: user.role }, SECRET, { expiresIn: '7d' });",
    "    res.status(201).json({ user, token });",
    "  } catch (e) { console.error(e); res.status(500).json({ error: 'Erro interno' }); }",
    "});",
    "router.post('/login', async (req: Request, res: Response) => {",
    "  try {",
    "    const { email, password } = req.body;",
    "    const user = await prisma.user.findUnique({ where: { email } });",
    "    if (!user || !(await bcrypt.compare(password, user.password))) return res.status(401).json({ error: 'Credenciais incorretas' });",
    "    const token = jwt.sign({ userId: user.id, role: user.role }, SECRET, { expiresIn: '7d' });",
    "    const { password: _, ...u } = user;",
    "    res.json({ user: u, token });",
    "  } catch (e) { res.status(500).json({ error: 'Erro interno' }); }",
    "});",
    "router.get('/me', async (req: Request, res: Response) => {",
    "  try {",
    "    const token = req.headers.authorization?.split(' ')[1];",
    "    if (!token) return res.status(401).json({ error: 'Nao autenticado' });",
    "    const d: any = jwt.verify(token, SECRET);",
    "    const user = await prisma.user.findUnique({ where: { id: d.userId }, select: { id: true, name: true, email: true, role: true, plan: true, xp: true, level: true, streak: true } });",
    "    res.json(user);",
    "  } catch { res.status(401).json({ error: 'Token invalido' }); }",
    "});",
    "export default router;"
].join('\n'), 'utf8');

// routes/tracks.ts
fs.writeFileSync(base + '/routes/tracks.ts', [
    "import { Router, Request, Response } from 'express';",
    "import jwt from 'jsonwebtoken';",
    "import prisma from '../lib/prisma';",
    "const router = Router();",
    "const SECRET = process.env.JWT_SECRET || 'secret';",
    "const uid = (req: Request) => { try { const t = req.headers.authorization?.split(' ')[1]; return t ? (jwt.verify(t, SECRET) as any).userId : null; } catch { return null; } };",
    "router.get('/', async (_: Request, res: Response) => {",
    "  try {",
    "    const tracks = await prisma.track.findMany({ orderBy: { order: 'asc' }, include: { modules: { orderBy: { order: 'asc' }, include: { lessons: { orderBy: { order: 'asc' }, select: { id: true, title: true, type: true, xpReward: true, order: true } } } } } });",
    "    res.json(tracks);",
    "  } catch { res.status(500).json({ error: 'Erro' }); }",
    "});",
    "router.get('/lessons/:id', async (req: Request, res: Response) => {",
    "  try {",
    "    const u = uid(req); if (!u) return res.status(401).json({ error: 'Auth required' });",
    "    const lesson = await prisma.lesson.findUnique({ where: { id: parseInt(req.params.id) } });",
    "    if (!lesson) return res.status(404).json({ error: 'Nao encontrado' });",
    "    res.json(lesson);",
    "  } catch { res.status(500).json({ error: 'Erro' }); }",
    "});",
    "router.post('/lessons/:id/complete', async (req: Request, res: Response) => {",
    "  try {",
    "    const userId = uid(req); if (!userId) return res.status(401).json({ error: 'Auth required' });",
    "    const lessonId = parseInt(req.params.id);",
    "    const lesson = await prisma.lesson.findUnique({ where: { id: lessonId } });",
    "    if (!lesson) return res.status(404).json({ error: 'Nao encontrado' });",
    "    await prisma.progress.upsert({ where: { userId_lessonId: { userId, lessonId } }, create: { userId, lessonId, completed: true, score: 100, completedAt: new Date() }, update: { completed: true, completedAt: new Date() } });",
    "    const user = await prisma.user.update({ where: { id: userId }, data: { xp: { increment: lesson.xpReward } }, select: { xp: true, level: true } });",
    "    const newLevel = Math.floor(user.xp / 100) + 1;",
    "    if (newLevel > user.level) await prisma.user.update({ where: { id: userId }, data: { level: newLevel } });",
    "    res.json({ xpEarned: lesson.xpReward, totalXp: user.xp, level: Math.max(newLevel, user.level) });",
    "  } catch { res.status(500).json({ error: 'Erro' }); }",
    "});",
    "export default router;"
].join('\n'), 'utf8');

// routes/users.ts
fs.writeFileSync(base + '/routes/users.ts', [
    "import { Router, Request, Response } from 'express';",
    "import jwt from 'jsonwebtoken';",
    "import prisma from '../lib/prisma';",
    "const router = Router();",
    "const SECRET = process.env.JWT_SECRET || 'secret';",
    "const uid = (req: Request) => { try { const t = req.headers.authorization?.split(' ')[1]; return t ? (jwt.verify(t, SECRET) as any).userId : null; } catch { return null; } };",
    "router.get('/dashboard', async (req: Request, res: Response) => {",
    "  try {",
    "    const userId = uid(req); if (!userId) return res.status(401).json({ error: 'Auth required' });",
    "    const user = await prisma.user.findUnique({ where: { id: userId }, select: { id: true, name: true, email: true, role: true, plan: true, xp: true, level: true, streak: true, progress: { where: { completed: true }, include: { lesson: true }, take: 5 } } });",
    "    const totalCompleted = await prisma.progress.count({ where: { userId, completed: true } });",
    "    res.json({ ...user, totalCompleted });",
    "  } catch { res.status(500).json({ error: 'Erro' }); }",
    "});",
    "router.get('/leaderboard', async (_: Request, res: Response) => {",
    "  try { res.json(await prisma.user.findMany({ select: { id: true, name: true, xp: true, level: true }, orderBy: { xp: 'desc' }, take: 10 })); }",
    "  catch { res.status(500).json({ error: 'Erro' }); }",
    "});",
    "export default router;"
].join('\n'), 'utf8');

console.log('Todos os arquivos criados com sucesso!');
const files = fs.readdirSync(base, { recursive: true });
files.forEach(f => console.log(' -', f));
