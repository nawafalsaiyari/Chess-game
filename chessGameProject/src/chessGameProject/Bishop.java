package chessGameProject;

public class Bishop extends Piece{
	public Bishop(Color c) {
		super(c);
		value=3;
		first=true;
	}
	public boolean legalMove(Piece[][] board,Position from,Position to) {
		return (isDiagonalPath(from,to) 
				&& isNotBlockedDiagonaly(board,from,to)
				&& canLandOn(board,from,to));
	}
	public String toString() {
		return (this.color==Color.WHITE)? "B":"b";
	}
}
