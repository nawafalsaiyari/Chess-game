package chessGameProject;

public class Board {
	private Piece[][] board;
	public Board() {
		board = new Piece[8][8];
		initalizeBoard();
	}
	public void initalizeBoard() {
		board[0][0]= new Rook(Color.BLACK);
		board[0][1]=new Night(Color.BLACK);
		board[0][2]= new Bishop(Color.BLACK);
		board[0][3]= new Queen(Color.BLACK);
		board[0][4]= new King(Color.BLACK);
		board[0][5]= new Bishop(Color.BLACK);
		board[0][6]= new Night(Color.BLACK);
		board[0][7]= new Rook(Color.BLACK);
		board[7][0]= new Rook(Color.WHITE);
		board[7][1]=new Night(Color.WHITE);
		board[7][2]= new Bishop(Color.WHITE);
		board[7][3]= new Queen(Color.WHITE);
		board[7][4]= new King(Color.WHITE);
		board[7][5]= new Bishop(Color.WHITE);
		board[7][6]= new Night(Color.WHITE);
		board[7][7]= new Rook(Color.WHITE);
		for(int i= 0; i<8;i++) {
			board[1][i]= new Pawan(Color.BLACK);
			board[6][i]= new Pawan(Color.WHITE);
		}
	}
	public void clearBoard() {
		for(int row=0; row<8;row++) {
			for(int col=0; col<8;col++) {
				board[row][col]=null;
			}
		}
	}
	public String toString() {
		String s = "    a   b   c   d   e   f   g   h";
		for(int row=0; row<8;row++) {
			s+="\n"+(8-row)+"   ";
			for(int col=0; col<8; col++) {
				if(board[row][col]== null)
					s+="-   ";
				else
					s+= board[row][col]+"   ";
			}
			s+="\n";
		}
		return s+"\n    a   b   c   d   e   f   g   h\n";
	}
	public void PrintBoard() {
		System.out.print(this);
	}
	public void move(Position from, Position to) {
		Piece p = board[from.getRow()][from.getColumn()];
		board [to.getRow()][to.getColumn()]= p;
		board[from.getRow()][from.getColumn()]= null;
		if(p != null)
			p.moved();
	}
	public Piece getPieceat(Position square) {
		return board[square.getRow()][square.getColumn()];
	}
	public Position getKingPosition(Color c) {
		for(int i=0; i<8;i++) {
			for(int j=0;j<8;j++) {
				if(board[i][j] instanceof King && board[i][j].color==c)
					return new Position(i,j);
			}
		}
		return null;
	}
	public Piece[][] getBoard(){
		return board;
	}
}